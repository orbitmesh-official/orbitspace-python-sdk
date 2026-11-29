"""Exceptions intentionally omit response bodies, credentials and signed URLs."""
class OrbitSpaceError(Exception):
    pass


class ApiError(OrbitSpaceError):
    def __init__(self, status: int, code: str = "HTTP_ERROR", request_id: str = ""):
        self.status, self.code, self.request_id = status, code, request_id
        # Server-provided text remains structured data, never an exception message.
        super().__init__(f"OrbitSpace API request failed (HTTP {status})")


class TransportError(OrbitSpaceError):
    pass


class NetworkError(TransportError):
    pass


class DeadlineExceeded(OrbitSpaceError):
    pass


def api_error(response, body):
    obj = body if isinstance(body, dict) else {}
    nested = obj.get("error") if isinstance(obj.get("error"), dict) else {}
    code = obj.get("code")
    if not isinstance(code, str):
        code = obj.get("reason") or nested.get("code") or obj.get("type") or "HTTP_ERROR"
    request_id = response.headers.get("x-request-id") or obj.get("request_id") or nested.get("request_id") or ""
    return ApiError(response.status_code, str(code)[:200], str(request_id)[:200])
