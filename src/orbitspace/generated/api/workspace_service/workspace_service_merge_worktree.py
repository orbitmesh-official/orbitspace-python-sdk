from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.merge_worktree_request import MergeWorktreeRequest
from ...models.merge_worktree_response import MergeWorktreeResponse
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    source_worktree_id: str,
    *,
    body: MergeWorktreeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{workspace_id}/worktrees/{source_worktree_id}:merge".format(
            workspace_id=quote(str(workspace_id), safe=""),
            source_worktree_id=quote(str(source_worktree_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MergeWorktreeResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = MergeWorktreeResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MergeWorktreeResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    source_worktree_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MergeWorktreeRequest,
) -> Response[MergeWorktreeResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        source_worktree_id (str):
        body (MergeWorktreeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MergeWorktreeResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        source_worktree_id=source_worktree_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    source_worktree_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MergeWorktreeRequest,
) -> MergeWorktreeResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        source_worktree_id (str):
        body (MergeWorktreeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MergeWorktreeResponse | ProblemDetails
    """

    return sync_detailed(
        workspace_id=workspace_id,
        source_worktree_id=source_worktree_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    source_worktree_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MergeWorktreeRequest,
) -> Response[MergeWorktreeResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        source_worktree_id (str):
        body (MergeWorktreeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MergeWorktreeResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        source_worktree_id=source_worktree_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    source_worktree_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MergeWorktreeRequest,
) -> MergeWorktreeResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        source_worktree_id (str):
        body (MergeWorktreeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MergeWorktreeResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            source_worktree_id=source_worktree_id,
            client=client,
            body=body,
        )
    ).parsed
