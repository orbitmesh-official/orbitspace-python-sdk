from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_edge_resource_handles_response import (
    ListEdgeResourceHandlesResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    policy_scope_id: str | Unset = UNSET,
    host_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["policy_scope_id"] = policy_scope_id

    params["host_id"] = host_id

    params["include_inactive"] = include_inactive

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/edge-resource-handles",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListEdgeResourceHandlesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListEdgeResourceHandlesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListEdgeResourceHandlesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    host_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
) -> Response[ListEdgeResourceHandlesResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):
        host_id (str | Unset):
        include_inactive (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListEdgeResourceHandlesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
        host_id=host_id,
        include_inactive=include_inactive,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    host_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
) -> ListEdgeResourceHandlesResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):
        host_id (str | Unset):
        include_inactive (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListEdgeResourceHandlesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        policy_scope_id=policy_scope_id,
        host_id=host_id,
        include_inactive=include_inactive,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    host_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
) -> Response[ListEdgeResourceHandlesResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):
        host_id (str | Unset):
        include_inactive (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListEdgeResourceHandlesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
        host_id=host_id,
        include_inactive=include_inactive,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    host_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
) -> ListEdgeResourceHandlesResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):
        host_id (str | Unset):
        include_inactive (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListEdgeResourceHandlesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            policy_scope_id=policy_scope_id,
            host_id=host_id,
            include_inactive=include_inactive,
        )
    ).parsed
