import asyncio
import inspect
import json
import random
import time
from email.utils import parsedate_to_datetime
import httpx
from ._safety import secure_url, under, positive
from .errors import api_error, DeadlineExceeded, TransportError, NetworkError


class SafeHTTP(httpx.AsyncClient):
    """All helpers and generated operations pass through this boundary."""
    def __init__(self, base_url, token, token_provider, tenant_id, *, timeout=30, max_response_bytes=8 << 20,
                 max_retries=2, transport=None):
        self.api_origin = secure_url(base_url)
        if self.api_origin.path not in {'', '/'} or self.api_origin.query:
            raise ValueError("API base URL must be an origin without a path or query")
        if (token is None) == (token_provider is None):
            raise ValueError("Supply exactly one of token or token_provider")
        if isinstance(max_retries, bool) or not isinstance(max_retries, int) or not 0 <= max_retries <= 5:
            raise ValueError("max_retries must be between zero and five")
        self.request_deadline = positive(timeout, 'Request deadline')
        if isinstance(max_response_bytes,bool) or not isinstance(max_response_bytes,int) or not 1 <= max_response_bytes <= 64 << 20:
            raise ValueError('Response byte limit must be a positive integer up to 64 MiB')
        self.byte_limit = max_response_bytes
        self.retries = max_retries
        self._token, self._provider, self._tenant = token, token_provider, tenant_id
        super().__init__(base_url=self.api_origin, transport=transport, trust_env=False,
                         follow_redirects=False, timeout=self.request_deadline)

    async def _credential(self):
        value = self._token
        if self._provider is not None:
            value = self._provider.token() if hasattr(self._provider, 'token') else self._provider()
            if inspect.isawaitable(value):
                value = await value
        if not isinstance(value, str) or not value or any(c in value for c in '\r\n'):
            raise ValueError("A valid API access token is required")
        return value

    async def send(self, request, *, stream=False, auth=None, follow_redirects=False):
        if not under(request.url, self.api_origin, '/api/v1'):
            raise ValueError("API credentials are confined to the configured API origin and prefix")
        try:
            async with asyncio.timeout(self.request_deadline):
                request.headers.pop('cookie', None)
                request.headers['authorization'] = 'Bearer ' + await self._credential()
                if self._tenant:
                    request.headers['x-orbitspace-tenant'] = self._tenant
                request.headers.setdefault('accept', 'application/json')
                for attempt in range((0 if stream else self.retries) + 1):
                    response = None
                    try:
                        response = await super().send(request, stream=True, auth=None, follow_redirects=False)
                        retry = response.status_code in {408, 429, 500, 502, 503, 504}
                        if stream and 200 <= response.status_code < 300:
                            return response
                        content = bytearray()
                        try:
                            async for chunk in response.aiter_bytes():
                                content.extend(chunk)
                                if len(content) > self.byte_limit:
                                    raise TransportError("API response exceeds the configured byte limit")
                        finally:
                            await response.aclose()
                        completed = httpx.Response(response.status_code, headers=response.headers,
                                                   content=bytes(content), request=request, extensions=response.extensions)
                        if 200 <= response.status_code < 300:
                            return completed
                        if not retry or request.method not in {'GET', 'HEAD'} or stream or attempt >= self.retries:
                            try:
                                obj = json.loads(content)
                            except (ValueError, UnicodeError):
                                obj = {}
                            if response.status_code == 401 and hasattr(self._provider, 'invalidate'):
                                self._provider.invalidate()
                            raise api_error(completed, obj)
                        delay = retry_delay(response.headers.get('retry-after'), attempt)
                    except httpx.HTTPError:
                        if request.method not in {'GET', 'HEAD'} or stream or attempt >= self.retries:
                            raise NetworkError("API transport failed") from None
                        delay = retry_delay(None, attempt)
                    await asyncio.sleep(delay)
        except TimeoutError:
            raise DeadlineExceeded("API request deadline exceeded") from None


def retry_delay(value, attempt):
    delay = min(4.0, 0.1 * 2**attempt + random.random() * 0.1)
    if value:
        try:
            parsed = float(value)
        except ValueError:
            try:
                parsed = parsedate_to_datetime(value).timestamp() - time.time()
            except (ValueError, TypeError, OverflowError):
                parsed = delay
        if 0 <= parsed <= 10:
            delay = max(delay, parsed)
    return delay
