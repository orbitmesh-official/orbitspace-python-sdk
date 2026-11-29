import asyncio
import codecs
import inspect
import time
from dataclasses import dataclass
from collections.abc import AsyncIterator, Callable
import httpx
from ._safety import positive
from .errors import ApiError, DeadlineExceeded, TransportError, NetworkError


@dataclass(frozen=True)
class Event:
    id: str
    type: str
    data: str


@dataclass(frozen=True)
class StreamOptions:
    after: str = ''
    committed_cursor: Callable | None = None
    max_reconnects: int = 3
    max_event_bytes: int = 1 << 20

    def __post_init__(self):
        cursor(self.after)
        if not isinstance(self.max_reconnects, int) or not 0 <= self.max_reconnects <= 20:
            raise ValueError('Invalid SSE reconnect limit')
        if not isinstance(self.max_event_bytes, int) or not 1024 <= self.max_event_bytes <= 4 << 20:
            raise ValueError('Invalid SSE frame limit')


def cursor(value):
    if not isinstance(value, str) or len(value) > 4096 or any(c in value for c in '\r\n\x00'):
        raise ValueError('Invalid SSE cursor')
    return value


class Parser:
    def __init__(self, maximum, initial=''):
        self.maximum, self.size = maximum, 0
        self.line, self.data = [], []
        self.id, self.type = initial, 'message'
        self.cr = False
        self.retry = 0.2
        self.decoder = codecs.getincrementaldecoder('utf-8-sig')('strict')

    def feed(self, chunk):
        try:
            text = self.decoder.decode(chunk)
        except UnicodeError:
            raise TransportError('SSE contains invalid UTF-8') from None
        for char in text:
            self.size += len(char.encode('utf-8'))
            if self.size > self.maximum:
                raise TransportError('SSE frame exceeds the configured byte limit')
            if char == '\n' and self.cr:
                self.cr = False
                continue
            self.cr = char == '\r'
            if char not in '\r\n':
                self.line.append(char)
                continue
            line, self.line = ''.join(self.line), []
            if not line:
                event = Event(self.id, self.type, '\n'.join(self.data)) if self.data else None
                self.data, self.type, self.size = [], 'message', 0
                if event is not None:
                    yield event
                continue
            if line.startswith(':'):
                continue
            name, sep, value = line.partition(':')
            if value.startswith(' '):
                value = value[1:]
            if name == 'data':
                self.data.append(value)
            elif name == 'event':
                self.type = value
            elif name == 'id' and '\x00' not in value:
                self.id = cursor(value)
            elif name == 'retry' and value.isascii() and value.isdigit() and len(value) < 9:
                self.retry = min(10.0, int(value) / 1000)

    def finish(self):
        try:
            self.decoder.decode(b'', final=True)
        except UnicodeError:
            raise TransportError('SSE ends with invalid UTF-8') from None
        # Incomplete lines/frames at EOF never become committed events.


async def watch(client, operation_id, path_params, *, timeout: float, options=StreamOptions()) -> AsyncIterator[Event]:
    deadline = time.monotonic() + positive(timeout, 'Stream timeout')
    failure = None
    for attempt in range(options.max_reconnects + 1):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise DeadlineExceeded('SSE deadline exceeded')
        committed = options.committed_cursor() if options.committed_cursor else options.after
        if inspect.isawaitable(committed):
            committed = await asyncio.wait_for(committed, remaining)
        committed = cursor(committed)
        headers = {'accept': 'text/event-stream', 'cache-control': 'no-cache'}
        if committed:
            headers['last-event-id'] = committed
        request = client.http.build_request('GET', client.path(operation_id, path_params), headers=headers)
        response = None
        parser = Parser(options.max_event_bytes, committed)
        try:
            response = await asyncio.wait_for(client.http.send(request, stream=True), remaining)
            if response.status_code == 204:
                return
            if response.headers.get('content-type', '').split(';')[0].strip().lower() != 'text/event-stream':
                raise TransportError('Expected an SSE response')
            source = response.aiter_bytes().__aiter__()
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise DeadlineExceeded('SSE deadline exceeded')
                try:
                    chunk = await asyncio.wait_for(anext(source), remaining)
                except StopAsyncIteration:
                    parser.finish()
                    break
                for event in parser.feed(chunk):
                    yield event
            failure = TransportError('SSE ended before the consumer stopped')
        except ApiError as error:
            if error.status not in {408, 429, 500, 502, 503, 504}:
                raise
            failure = error
        except (httpx.HTTPError, NetworkError):
            failure = TransportError('SSE transport failed')
        except TimeoutError:
            raise DeadlineExceeded('SSE deadline exceeded') from None
        finally:
            if response:
                await response.aclose()
        if attempt == options.max_reconnects:
            raise failure
        await asyncio.sleep(min(max(0.01, parser.retry), max(0, deadline - time.monotonic())))
