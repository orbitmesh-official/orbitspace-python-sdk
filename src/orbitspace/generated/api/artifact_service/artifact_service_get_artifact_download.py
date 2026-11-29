from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.artifact_download import ArtifactDownload
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    ttl: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ttl"] = ttl

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/artifacts/{id}/download".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ArtifactDownload | ProblemDetails:
    if response.status_code == 200:
        response_200 = ArtifactDownload.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ArtifactDownload | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl: str | Unset = UNSET,
) -> Response[ArtifactDownload | ProblemDetails]:
    """
    Args:
        id (str):
        ttl (str | Unset): Represents a a duration between -315,576,000,000s and 315,576,000,000s
            (around 10000 years). Precision is in nanoseconds. 1 nanosecond is represented as
            0.000000001s

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ArtifactDownload | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        ttl=ttl,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl: str | Unset = UNSET,
) -> ArtifactDownload | ProblemDetails | None:
    """
    Args:
        id (str):
        ttl (str | Unset): Represents a a duration between -315,576,000,000s and 315,576,000,000s
            (around 10000 years). Precision is in nanoseconds. 1 nanosecond is represented as
            0.000000001s

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ArtifactDownload | ProblemDetails
    """

    return sync_detailed(
        id=id,
        client=client,
        ttl=ttl,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl: str | Unset = UNSET,
) -> Response[ArtifactDownload | ProblemDetails]:
    """
    Args:
        id (str):
        ttl (str | Unset): Represents a a duration between -315,576,000,000s and 315,576,000,000s
            (around 10000 years). Precision is in nanoseconds. 1 nanosecond is represented as
            0.000000001s

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ArtifactDownload | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        ttl=ttl,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl: str | Unset = UNSET,
) -> ArtifactDownload | ProblemDetails | None:
    """
    Args:
        id (str):
        ttl (str | Unset): Represents a a duration between -315,576,000,000s and 315,576,000,000s
            (around 10000 years). Precision is in nanoseconds. 1 nanosecond is represented as
            0.000000001s

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ArtifactDownload | ProblemDetails
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            ttl=ttl,
        )
    ).parsed
