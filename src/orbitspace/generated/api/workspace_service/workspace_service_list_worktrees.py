from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_worktrees_response import ListWorktreesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace_id: str,
    *,
    include_closed: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_closed"] = include_closed

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{workspace_id}/worktrees".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWorktreesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWorktreesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWorktreesResponse | ProblemDetails]:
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
    include_closed: bool | Unset = UNSET,
) -> Response[ListWorktreesResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        include_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorktreesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        include_closed=include_closed,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_closed: bool | Unset = UNSET,
) -> ListWorktreesResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        include_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorktreesResponse | ProblemDetails
    """

    return sync_detailed(
        workspace_id=workspace_id,
        client=client,
        include_closed=include_closed,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_closed: bool | Unset = UNSET,
) -> Response[ListWorktreesResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        include_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorktreesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        include_closed=include_closed,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_closed: bool | Unset = UNSET,
) -> ListWorktreesResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        include_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorktreesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            client=client,
            include_closed=include_closed,
        )
    ).parsed
