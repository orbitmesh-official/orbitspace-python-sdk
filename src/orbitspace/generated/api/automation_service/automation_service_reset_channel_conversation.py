from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.channel_access import ChannelAccess
from ...models.problem_details import ProblemDetails
from ...models.reset_channel_conversation_request import ResetChannelConversationRequest
from ...types import Response


def _get_kwargs(
    source_id: str,
    id: str,
    *,
    body: ResetChannelConversationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/automation-sources/{source_id}/channel-access/{id}:resetConversation".format(
            source_id=quote(str(source_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChannelAccess | ProblemDetails:
    if response.status_code == 200:
        response_200 = ChannelAccess.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChannelAccess | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    source_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ResetChannelConversationRequest,
) -> Response[ChannelAccess | ProblemDetails]:
    """
    Args:
        source_id (str):
        id (str):
        body (ResetChannelConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelAccess | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ResetChannelConversationRequest,
) -> ChannelAccess | ProblemDetails | None:
    """
    Args:
        source_id (str):
        id (str):
        body (ResetChannelConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelAccess | ProblemDetails
    """

    return sync_detailed(
        source_id=source_id,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    source_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ResetChannelConversationRequest,
) -> Response[ChannelAccess | ProblemDetails]:
    """
    Args:
        source_id (str):
        id (str):
        body (ResetChannelConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelAccess | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ResetChannelConversationRequest,
) -> ChannelAccess | ProblemDetails | None:
    """
    Args:
        source_id (str):
        id (str):
        body (ResetChannelConversationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelAccess | ProblemDetails
    """

    return (
        await asyncio_detailed(
            source_id=source_id,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
