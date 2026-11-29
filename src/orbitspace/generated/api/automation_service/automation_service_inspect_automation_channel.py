from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.inspect_automation_channel_request import InspectAutomationChannelRequest
from ...models.inspect_automation_channel_response import (
    InspectAutomationChannelResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    source_id: str,
    *,
    body: InspectAutomationChannelRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/automation-sources/{source_id}/channel:inspect".format(
            source_id=quote(str(source_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InspectAutomationChannelResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = InspectAutomationChannelResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InspectAutomationChannelResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: InspectAutomationChannelRequest,
) -> Response[InspectAutomationChannelResponse | ProblemDetails]:
    """
    Args:
        source_id (str):
        body (InspectAutomationChannelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InspectAutomationChannelResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: InspectAutomationChannelRequest,
) -> InspectAutomationChannelResponse | ProblemDetails | None:
    """
    Args:
        source_id (str):
        body (InspectAutomationChannelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InspectAutomationChannelResponse | ProblemDetails
    """

    return sync_detailed(
        source_id=source_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: InspectAutomationChannelRequest,
) -> Response[InspectAutomationChannelResponse | ProblemDetails]:
    """
    Args:
        source_id (str):
        body (InspectAutomationChannelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InspectAutomationChannelResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: InspectAutomationChannelRequest,
) -> InspectAutomationChannelResponse | ProblemDetails | None:
    """
    Args:
        source_id (str):
        body (InspectAutomationChannelRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InspectAutomationChannelResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            source_id=source_id,
            client=client,
            body=body,
        )
    ).parsed
