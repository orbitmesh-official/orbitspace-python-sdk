from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.revoke_workspace_delegation_grant_request import (
    RevokeWorkspaceDelegationGrantRequest,
)
from ...models.workspace_delegation_grant import WorkspaceDelegationGrant
from ...types import Response


def _get_kwargs(
    target_workspace_id: str,
    id: str,
    *,
    body: RevokeWorkspaceDelegationGrantRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{target_workspace_id}/delegation-grants/{id}:revoke".format(
            target_workspace_id=quote(str(target_workspace_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | WorkspaceDelegationGrant:
    if response.status_code == 200:
        response_200 = WorkspaceDelegationGrant.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProblemDetails | WorkspaceDelegationGrant]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    target_workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeWorkspaceDelegationGrantRequest,
) -> Response[ProblemDetails | WorkspaceDelegationGrant]:
    """
    Args:
        target_workspace_id (str):
        id (str):
        body (RevokeWorkspaceDelegationGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | WorkspaceDelegationGrant]
    """

    kwargs = _get_kwargs(
        target_workspace_id=target_workspace_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    target_workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeWorkspaceDelegationGrantRequest,
) -> ProblemDetails | WorkspaceDelegationGrant | None:
    """
    Args:
        target_workspace_id (str):
        id (str):
        body (RevokeWorkspaceDelegationGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | WorkspaceDelegationGrant
    """

    return sync_detailed(
        target_workspace_id=target_workspace_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    target_workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeWorkspaceDelegationGrantRequest,
) -> Response[ProblemDetails | WorkspaceDelegationGrant]:
    """
    Args:
        target_workspace_id (str):
        id (str):
        body (RevokeWorkspaceDelegationGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | WorkspaceDelegationGrant]
    """

    kwargs = _get_kwargs(
        target_workspace_id=target_workspace_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    target_workspace_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeWorkspaceDelegationGrantRequest,
) -> ProblemDetails | WorkspaceDelegationGrant | None:
    """
    Args:
        target_workspace_id (str):
        id (str):
        body (RevokeWorkspaceDelegationGrantRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | WorkspaceDelegationGrant
    """

    return (
        await asyncio_detailed(
            target_workspace_id=target_workspace_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
