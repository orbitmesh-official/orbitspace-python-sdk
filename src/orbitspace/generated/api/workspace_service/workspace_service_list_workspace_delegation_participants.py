from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_workspace_delegation_participants_response import (
    ListWorkspaceDelegationParticipantsResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    source_workspace_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{source_workspace_id}/delegation-participants".format(
            source_workspace_id=quote(str(source_workspace_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWorkspaceDelegationParticipantsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWorkspaceDelegationParticipantsResponse.from_dict(
            response.json()
        )

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWorkspaceDelegationParticipantsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    source_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ListWorkspaceDelegationParticipantsResponse | ProblemDetails]:
    """
    Args:
        source_workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkspaceDelegationParticipantsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_workspace_id=source_workspace_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ListWorkspaceDelegationParticipantsResponse | ProblemDetails | None:
    """
    Args:
        source_workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkspaceDelegationParticipantsResponse | ProblemDetails
    """

    return sync_detailed(
        source_workspace_id=source_workspace_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    source_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ListWorkspaceDelegationParticipantsResponse | ProblemDetails]:
    """
    Args:
        source_workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkspaceDelegationParticipantsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_workspace_id=source_workspace_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ListWorkspaceDelegationParticipantsResponse | ProblemDetails | None:
    """
    Args:
        source_workspace_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkspaceDelegationParticipantsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            source_workspace_id=source_workspace_id,
            client=client,
        )
    ).parsed
