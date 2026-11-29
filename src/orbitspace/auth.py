"""Loop-bound, cancellation-safe OAuth client-credentials token provider."""
import asyncio
import inspect
import time
from collections.abc import Callable
from urllib.parse import quote
import httpx
from ._safety import secure_url, positive
from .errors import ApiError, TransportError, DeadlineExceeded


class ClientCredentials:
    def __init__(self, token_url: str, client_id: str, *, client_secret: str | None = None,
                 scope: str = "", method: str = "client_secret_basic", assertion: Callable | None = None,
                 timeout: float = 30, transport: httpx.AsyncBaseTransport | None = None):
        self._url = secure_url(token_url)
        if not client_id or method not in {'client_secret_basic', 'client_secret_post', 'private_key_jwt'}:
            raise ValueError("Unsupported OAuth client credentials configuration")
        if method == 'private_key_jwt' and assertion is None or method != 'private_key_jwt' and not client_secret:
            raise ValueError("The selected client authentication requires its credential")
        self._id, self._secret, self._scope, self._method, self._assertion = client_id, client_secret, scope, method, assertion
        self._timeout = positive(timeout, 'OAuth timeout')
        self._transport = transport
        self._http = None
        self._loop = None
        self._task = None
        self._task_generation = -1
        self._tasks = set()
        self._cached = None
        self._expires = 0.0
        self._generation = 0
        self._closed = False

    def invalidate(self):
        self._generation += 1
        self._cached, self._expires = None, 0.0

    async def token(self) -> str:
        if self._closed:
            raise RuntimeError("Token provider is closed")
        loop = asyncio.get_running_loop()
        if self._loop is not None and self._loop is not loop:
            raise RuntimeError("Use a separate OAuth provider per event loop or sync client")
        self._loop = loop
        while True:
            if self._cached and time.monotonic() < self._expires:
                return self._cached
            generation = self._generation
            # There is no await before assignment, so issuance starts once per loop.
            if self._task is None or self._task.done() or self._task_generation != generation:
                self._task = asyncio.create_task(self._issue(generation))
                self._task_generation = generation
                self._tasks.add(self._task)
                self._task.add_done_callback(self._tasks.discard)
                self._task.add_done_callback(lambda task: None if task.cancelled() else task.exception())
            token = await asyncio.shield(self._task)
            if generation == self._generation:
                return token

    async def _issue(self, generation):
        data = {'grant_type': 'client_credentials'}
        if self._scope:
            data['scope'] = self._scope
        auth = None
        if self._method == 'client_secret_basic':
            # RFC 6749 section 2.3.1 uses form encoding before HTTP Basic.
            auth = httpx.BasicAuth(quote(self._id, safe=''), quote(self._secret, safe=''))
        else:
            data['client_id'] = self._id
            if self._method == 'client_secret_post':
                data['client_secret'] = self._secret
            else:
                value = self._assertion(str(self._url))
                data['client_assertion'] = await value if inspect.isawaitable(value) else value
                data['client_assertion_type'] = 'urn:ietf:params:oauth:client-assertion-type:jwt-bearer'
        if self._http is None:
            self._http = httpx.AsyncClient(transport=self._transport, trust_env=False, follow_redirects=False, timeout=self._timeout)
        try:
            async with asyncio.timeout(self._timeout):
                async with self._http.stream('POST', self._url, data=data, auth=auth) as response:
                    content = bytearray()
                    async for chunk in response.aiter_bytes():
                        content.extend(chunk)
                        if len(content) > 65536:
                            raise TransportError("OAuth response exceeds the allowed size")
                    if response.status_code != 200:
                        raise ApiError(response.status_code, 'OAUTH_TOKEN_FAILED')
                    import json
                    body = json.loads(content)
        except TimeoutError:
            raise DeadlineExceeded("OAuth deadline exceeded") from None
        except (httpx.HTTPError, ValueError):
            raise TransportError("OAuth token request failed") from None
        if not isinstance(body, dict):
            raise TransportError('Invalid OAuth token response')
        token = body.get('access_token')
        if not isinstance(token, str) or not token or '\r' in token or '\n' in token or str(body.get('token_type', '')).lower() != 'bearer':
            raise TransportError("OAuth did not return a Bearer access token")
        ttl = body.get('expires_in')
        if generation == self._generation and isinstance(ttl, (int, float)) and not isinstance(ttl, bool) and 0 < ttl < 31536000:
            self._cached = token
            self._expires = time.monotonic() + max(0, ttl - min(30, ttl / 10))
        return token

    async def aclose(self):
        self._closed = True
        tasks = list(self._tasks)
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        if self._http:
            await self._http.aclose()
        self.invalidate()
