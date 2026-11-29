from __future__ import annotations
import asyncio
import hashlib
import os
import re
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import httpx
from . import models
from ._safety import secure_url, under, safe_path, positive
from .errors import DeadlineExceeded, TransportError


@dataclass(frozen=True)
class Destination:
    origin: str
    path_prefix: str

    def __post_init__(self):
        base = secure_url(self.origin)
        if base.path not in {'', '/'} or base.query or not self.path_prefix.startswith('/') or any(c in self.path_prefix for c in '?#'):
            raise ValueError('An exact artifact origin and path prefix are required')
        safe_path(httpx.URL(self.origin.rstrip('/') + self.path_prefix))


@dataclass(frozen=True)
class DownloadResult:
    size_bytes: int
    sha256: str
    content_type: str


class Artifacts:
    def __init__(self, client):
        self.client = client

    async def get(self, id: str) -> models.Artifact:
        return await self.client.call('ArtifactService_GetArtifact', models.Artifact, path_params={'id':id})

    async def download_receipt(self, id: str) -> models.ArtifactDownload:
        return await self.client.call('ArtifactService_GetArtifactDownload', models.ArtifactDownload, path_params={'id':id})

    async def download_file(self, id: str, destination: str | Path, *, max_bytes: int, timeout: float,
                            destinations: tuple[Destination, ...] = ()) -> DownloadResult:
        stage = None
        if isinstance(max_bytes,bool) or not isinstance(max_bytes,int) or max_bytes < 1:
            raise ValueError('Download byte limit must be a positive integer')
        limit = max_bytes
        try:
            async with asyncio.timeout(positive(timeout, 'Download timeout')):
                receipt = await self.download_receipt(id)
                size, checksum, expiry = receipt.size_bytes, receipt.checksum_sha256, receipt.expires_at
                if not isinstance(size, str) or not re.fullmatch(r'0|[1-9][0-9]*', size) or len(size) > 20 or int(size) > limit:
                    raise ValueError('Invalid or oversized artifact receipt')
                if not isinstance(checksum, str) or not re.fullmatch('[a-f0-9]{64}', checksum):
                    raise ValueError('A SHA-256 artifact checksum is required')
                if not isinstance(expiry, datetime) or expiry.tzinfo is None or datetime.now(timezone.utc) >= expiry:
                    raise ValueError('Artifact receipt has expired or lacks an expiry')
                url = secure_url(receipt.url)
                allowed = destinations or (Destination(str(self.client.http.api_origin), '/api/v1/artifact-downloads'),)
                if not any(under(url, secure_url(d.origin), d.path_prefix.rstrip('/')) for d in allowed):
                    raise ValueError('Artifact destination is not allowed')
                target = Path(destination).absolute()
                fd, filename = tempfile.mkstemp(prefix='.orbitspace-download-', dir=target.parent)
                stage = Path(filename)
                digest, count = hashlib.sha256(), 0
                with os.fdopen(fd, 'wb') as output:
                    # This client never receives an API token, tenant header, auth or cookie jar.
                    async with httpx.AsyncClient(transport=self.client.download_transport, trust_env=False,
                                                follow_redirects=False, timeout=min(30, timeout)) as http:
                        try:
                            async with http.stream('GET', url) as response:
                                if response.status_code != 200:
                                    raise TransportError('Artifact download failed')
                                if response.headers.get('content-encoding', 'identity').lower() != 'identity':
                                    raise TransportError('Artifact content encoding is not supported')
                                async for chunk in response.aiter_raw():
                                    count += len(chunk)
                                    if count > limit or count > int(size):
                                        raise TransportError('Artifact exceeds its byte limit')
                                    if datetime.now(timezone.utc) >= expiry:
                                        raise TransportError('Artifact receipt expired during download')
                                    digest.update(chunk); output.write(chunk)
                        except httpx.HTTPError:
                            raise TransportError('Artifact transport failed') from None
                    if count != int(size) or digest.hexdigest() != checksum:
                        raise TransportError('Artifact size or checksum verification failed')
                    output.flush(); os.fsync(output.fileno())
                os.replace(stage, target)
                stage = None
                return DownloadResult(count, checksum, receipt.content_type if isinstance(receipt.content_type, str) else '')
        except TimeoutError:
            raise DeadlineExceeded('Artifact download deadline exceeded') from None
        finally:
            if stage is not None:
                stage.unlink(missing_ok=True)
