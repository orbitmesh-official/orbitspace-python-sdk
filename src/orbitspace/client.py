from __future__ import annotations
import asyncio
import concurrent.futures
import inspect
import json
import re
import threading
from importlib.resources import files
from typing import Any, TypeVar
import httpx
from ._http import SafeHTTP
from ._safety import identifier
from .errors import TransportError
from .generated.client import Client as GeneratedClient
from . import resources
from . import sync_resources
from .artifacts import Artifacts

T = TypeVar('T')
OPERATIONS = {op['operationId']:op for op in json.loads((files(__package__) / 'public-contract.json').read_text())['operations']}


class AsyncOrbitSpaceClient:
    def __init__(self, *, token: str | None = None, token_provider=None, tenant_id: str = '',
                 base_url: str = 'https://api.orbitspace.dev', timeout: float = 30, max_retries: int = 2,
                 max_response_bytes: int = 8 << 20, transport: httpx.AsyncBaseTransport | None = None,
                 download_transport: httpx.AsyncBaseTransport | None = None):
        self.http = SafeHTTP(base_url, token, token_provider, tenant_id, timeout=timeout,
                             max_response_bytes=max_response_bytes, max_retries=max_retries, transport=transport)
        self.download_transport = download_transport
        self.api = GeneratedClient(base_url=base_url).set_async_httpx_client(self.http)
        self.tasks, self.invocations, self.goals = resources.Tasks(self), resources.Invocations(self), resources.Goals(self)
        self.approvals, self.artifacts = resources.Approvals(self), Artifacts(self)
        self._closed = False

    def path(self, operation_id: str, params=None):
        op = OPERATIONS[operation_id]
        params = params or {}
        expected = set(re.findall(r'\{([^}]+)\}', op['path']))
        if set(params) != expected:
            raise ValueError('Path parameters do not match the public operation')
        return op['path'].format_map({key: identifier(value) for key, value in params.items()})

    def event_params(self, operation_id, id):
        keys = re.findall(r'\{([^}]+)\}', OPERATIONS[operation_id]['path'])
        if len(keys) != 1:
            raise ValueError('Expected one execution event resource')
        return {keys[0]:id}

    async def call(self, operation_id: str, model: type[T], *, path_params=None, body=None, query=None) -> T:
        op = OPERATIONS[operation_id]
        response = await self.http.request(op['method'], self.path(operation_id, path_params), params=query, **({'json':body} if body is not None else {}))
        try:
            value = response.json()
            return model.from_dict(value) if model is not dict else value
        except (ValueError, TypeError, KeyError, AttributeError):
            raise TransportError('API response does not match the public model') from None

    async def aclose(self):
        if self._closed:
            return
        self._closed = True
        await self.http.aclose()
        provider = self.http._provider
        if hasattr(provider, 'aclose'):
            await provider.aclose()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        await self.aclose()


class _Loop:
    """Dedicated async I/O loop gives sync calls the same cancellation/deadline rules."""
    def __init__(self):
        self.loop = asyncio.new_event_loop()
        self.thread = threading.Thread(target=self.loop.run_forever, name='orbitspace-sdk-io', daemon=True)
        self.thread.start()
        self.closed = False

    def run(self, awaitable):
        if self.closed or threading.current_thread() is self.thread:
            if inspect.iscoroutine(awaitable):
                awaitable.close()
            raise RuntimeError('Sync client is closed or reentered from its I/O thread')
        async def wait():
            return await awaitable
        future = asyncio.run_coroutine_threadsafe(wait(), self.loop)
        try:
            return future.result()
        except BaseException:
            future.cancel()
            raise

    def iterate(self, stream):
        try:
            while True:
                try:
                    yield self.run(anext(stream))
                except StopAsyncIteration:
                    return
        finally:
            if not self.closed:
                self.run(stream.aclose())

    def close(self):
        async def shutdown():
            current = asyncio.current_task()
            pending = [task for task in asyncio.all_tasks() if task is not current]
            for task in pending:
                task.cancel()
            await asyncio.gather(*pending, return_exceptions=True)
            await self.loop.shutdown_asyncgens()
        self.run(shutdown())
        self.closed = True
        self.loop.call_soon_threadsafe(self.loop.stop)
        self.thread.join(timeout=5)
        if not self.thread.is_alive():
            self.loop.close()


class _SyncTransport(httpx.BaseTransport):
    def __init__(self, runner, client):
        self.runner, self.client = runner, client

    def handle_request(self, request):
        return self.runner.run(self.client.http.send(request))


class OrbitSpaceClient:
    tasks: sync_resources.Tasks
    invocations: sync_resources.Invocations
    goals: sync_resources.Goals
    approvals: sync_resources.Approvals
    artifacts: sync_resources.Artifacts
    api: GeneratedClient

    def __init__(self, *, token: str | None = None, token_provider=None, tenant_id: str = '',
                 base_url: str = 'https://api.orbitspace.dev', timeout: float = 30, max_retries: int = 2,
                 max_response_bytes: int = 8 << 20, transport: httpx.AsyncBaseTransport | None = None,
                 download_transport: httpx.AsyncBaseTransport | None = None):
        from .sync_resources import Tasks, Invocations, Goals, Approvals, Artifacts as SyncArtifacts
        self._runner = _Loop()
        try:
            self._async = AsyncOrbitSpaceClient(token=token,token_provider=token_provider,tenant_id=tenant_id,base_url=base_url,timeout=timeout,max_retries=max_retries,max_response_bytes=max_response_bytes,transport=transport,download_transport=download_transport)
            self._http = httpx.Client(base_url=str(self._async.http.api_origin), transport=_SyncTransport(self._runner, self._async), trust_env=False)
            self.api = GeneratedClient(base_url=str(self._async.http.api_origin)).set_httpx_client(self._http)
            for name, service in [('tasks',Tasks),('invocations',Invocations),('goals',Goals),('approvals',Approvals),('artifacts',SyncArtifacts)]:
                setattr(self, name, service(self._runner, getattr(self._async, name)))
            self._closed = False
        except BaseException:
            self._runner.close()
            raise

    def close(self):
        if not self._closed:
            self._closed = True
            try:
                self._http.close()
                self._runner.run(self._async.aclose())
            finally:
                self._runner.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
