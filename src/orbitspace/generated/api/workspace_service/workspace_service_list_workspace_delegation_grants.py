from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_workspace_delegation_grants_response import (
    ListWorkspaceDelegationGrantsResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    target_workspace_id: str,
    *,
    include_revoked: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_revoked"] = include_revoked

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{target_workspace_id}/delegation-grants".format(
            target_workspace_id=quote(str(target_workspace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWorkspaceDelegationGrantsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWorkspaceDelegationGrantsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWorkspaceDelegationGrantsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    target_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_revoked: bool | Unset = UNSET,
) -> Response[ListWorkspaceDelegationGrantsResponse | ProblemDetails]:
    """
    Args:
        target_workspace_id (str):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkspaceDelegationGrantsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        target_workspace_id=target_workspace_id,
        include_revoked=include_revoked,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    target_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_revoked: bool | Unset = UNSET,
) -> ListWorkspaceDelegationGrantsResponse | ProblemDetails | None:
    """
    Args:
        target_workspace_id (str):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkspaceDelegationGrantsResponse | ProblemDetails
    """

    return sync_detailed(
        target_workspace_id=target_workspace_id,
        client=client,
        include_revoked=include_revoked,
    ).parsed


async def asyncio_detailed(
    target_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_revoked: bool | Unset = UNSET,
) -> Response[ListWorkspaceDelegationGrantsResponse | ProblemDetails]:
    """
    Args:
        target_workspace_id (str):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkspaceDelegationGrantsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        target_workspace_id=target_workspace_id,
        include_revoked=include_revoked,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    target_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_revoked: bool | Unset = UNSET,
) -> ListWorkspaceDelegationGrantsResponse | ProblemDetails | None:
    """
    Args:
        target_workspace_id (str):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkspaceDelegationGrantsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            target_workspace_id=target_workspace_id,
            client=client,
            include_revoked=include_revoked,
        )
    ).parsed
