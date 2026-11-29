from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_workspace_repositories_response import (
    ListWorkspaceRepositoriesResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace_id: str,
    *,
    include_removed: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_removed"] = include_removed

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{workspace_id}/repositories".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWorkspaceRepositoriesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWorkspaceRepositoriesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWorkspaceRepositoriesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_removed: bool | Unset = UNSET,
) -> Response[ListWorkspaceRepositoriesResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        include_removed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkspaceRepositoriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        include_removed=include_removed,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_removed: bool | Unset = UNSET,
) -> ListWorkspaceRepositoriesResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        include_removed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkspaceRepositoriesResponse | ProblemDetails
    """

    return sync_detailed(
        workspace_id=workspace_id,
        client=client,
        include_removed=include_removed,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_removed: bool | Unset = UNSET,
) -> Response[ListWorkspaceRepositoriesResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        include_removed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkspaceRepositoriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        include_removed=include_removed,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_removed: bool | Unset = UNSET,
) -> ListWorkspaceRepositoriesResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        include_removed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkspaceRepositoriesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            client=client,
            include_removed=include_removed,
        )
    ).parsed
