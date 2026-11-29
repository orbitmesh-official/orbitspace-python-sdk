import ipaddress
import math
import re
from urllib.parse import unquote
import httpx


def secure_url(value: str) -> httpx.URL:
    try:
        url = httpx.URL(value)
    except (ValueError, httpx.InvalidURL):
        raise ValueError("Invalid URL") from None
    try:
        loopback = url.host == "localhost" or ipaddress.ip_address(url.host).is_loopback
    except ValueError:
        loopback = url.host == "localhost"
    if (not url.is_absolute_url or url.username or url.password or url.fragment or
            url.scheme != "https" and not (url.scheme == "http" and loopback)):
        raise ValueError("HTTPS is required (HTTP is allowed only on loopback)")
    return url


def origin(url: httpx.URL):
    return url.scheme, url.host, url.port


def safe_path(url: httpx.URL):
    raw = url.raw_path.split(b"?", 1)[0].decode("ascii")
    # Inspect repeated encodings: proxies may decode before routing.
    for _ in range(5):
        if "\\" in raw or any(s in {".", ".."} for s in raw.split("/")) or any(ord(c) < 32 for c in raw):
            raise ValueError("Unsafe API path")
        decoded = unquote(raw, errors="strict")
        if decoded == raw:
            return raw
        if decoded.count('/') != raw.count('/'):
            raise ValueError("Encoded path separators are not allowed")
        raw = decoded
    raise ValueError("Excessive URL encoding")


def under(url: httpx.URL, base: httpx.URL, prefix: str):
    path = safe_path(url)
    return origin(url) == origin(base) and (path == prefix or path.startswith(prefix.rstrip('/') + '/'))


def identifier(value: str):
    if not isinstance(value, str) or not value or len(value) > 512 or any(c in value for c in '/\\?#%\r\n') or value in {'.', '..'}:
        raise ValueError("A single resource identifier is required")
    from urllib.parse import quote
    return quote(value, safe="")


def positive(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")
    return float(value)


def versioned(body):
    value = body.get("expected_state_version")
    if not isinstance(value, str) or not re.fullmatch(r"0|[1-9][0-9]*", value) or int(value) >= 2**64:
        raise ValueError("expected_state_version must be a canonical uint64 decimal string")


def keyed(body):
    if not isinstance(body.get("idempotency_key"), str) or not body['idempotency_key']:
        raise ValueError("A persistent idempotency_key is required")


def payload(value):
    if hasattr(value, 'to_dict'):
        return value.to_dict()
    if not isinstance(value, dict):
        raise TypeError("Expected a generated model or JSON object")
    return value
