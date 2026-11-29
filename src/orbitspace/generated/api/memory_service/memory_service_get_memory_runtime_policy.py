from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.memory_runtime_policy import MemoryRuntimePolicy
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    scope: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["scope"] = scope

    params["resource_id"] = resource_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/memory-runtime-policy",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MemoryRuntimePolicy | ProblemDetails:
    if response.status_code == 200:
        response_200 = MemoryRuntimePolicy.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MemoryRuntimePolicy | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    scope: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
) -> Response[MemoryRuntimePolicy | ProblemDetails]:
    """
    Args:
        scope (str | Unset):
        resource_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemoryRuntimePolicy | ProblemDetails]
    """

    kwargs = _get_kwargs(
        scope=scope,
        resource_id=resource_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    scope: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
) -> MemoryRuntimePolicy | ProblemDetails | None:
    """
    Args:
        scope (str | Unset):
        resource_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemoryRuntimePolicy | ProblemDetails
    """

    return sync_detailed(
        client=client,
        scope=scope,
        resource_id=resource_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    scope: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
) -> Response[MemoryRuntimePolicy | ProblemDetails]:
    """
    Args:
        scope (str | Unset):
        resource_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemoryRuntimePolicy | ProblemDetails]
    """

    kwargs = _get_kwargs(
        scope=scope,
        resource_id=resource_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    scope: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
) -> MemoryRuntimePolicy | ProblemDetails | None:
    """
    Args:
        scope (str | Unset):
        resource_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemoryRuntimePolicy | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            scope=scope,
            resource_id=resource_id,
        )
    ).parsed
