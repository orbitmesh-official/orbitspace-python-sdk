from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.remove_workspace_agent_request import RemoveWorkspaceAgentRequest
from ...models.workspace_agent_binding import WorkspaceAgentBinding
from ...types import Response


def _get_kwargs(
    workspace_id: str,
    id: str,
    *,
    body: RemoveWorkspaceAgentRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{workspace_id}/agents/{id}:remove".format(
            workspace_id=quote(str(workspace_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | WorkspaceAgentBinding:
    if response.status_code == 200:
        response_200 = WorkspaceAgentBinding.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProblemDetails | WorkspaceAgentBinding]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveWorkspaceAgentRequest,
) -> Response[ProblemDetails | WorkspaceAgentBinding]:
    """
    Args:
        workspace_id (str):
        id (str):
        body (RemoveWorkspaceAgentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | WorkspaceAgentBinding]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveWorkspaceAgentRequest,
) -> ProblemDetails | WorkspaceAgentBinding | None:
    """
    Args:
        workspace_id (str):
        id (str):
        body (RemoveWorkspaceAgentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | WorkspaceAgentBinding
    """

    return sync_detailed(
        workspace_id=workspace_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveWorkspaceAgentRequest,
) -> Response[ProblemDetails | WorkspaceAgentBinding]:
    """
    Args:
        workspace_id (str):
        id (str):
        body (RemoveWorkspaceAgentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | WorkspaceAgentBinding]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RemoveWorkspaceAgentRequest,
) -> ProblemDetails | WorkspaceAgentBinding | None:
    """
    Args:
        workspace_id (str):
        id (str):
        body (RemoveWorkspaceAgentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | WorkspaceAgentBinding
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
