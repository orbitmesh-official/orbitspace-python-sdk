from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.mcp_discovery import MCPDiscovery
from ...models.problem_details import ProblemDetails
from ...models.request_mcp_discovery_request import RequestMCPDiscoveryRequest
from ...types import Response


def _get_kwargs(
    registry_resource_id: str,
    *,
    body: RequestMCPDiscoveryRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/mcp-servers/{registry_resource_id}/discoveries".format(
            registry_resource_id=quote(str(registry_resource_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MCPDiscovery | ProblemDetails:
    if response.status_code == 200:
        response_200 = MCPDiscovery.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MCPDiscovery | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestMCPDiscoveryRequest,
) -> Response[MCPDiscovery | ProblemDetails]:
    """
    Args:
        registry_resource_id (str):
        body (RequestMCPDiscoveryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MCPDiscovery | ProblemDetails]
    """

    kwargs = _get_kwargs(
        registry_resource_id=registry_resource_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestMCPDiscoveryRequest,
) -> MCPDiscovery | ProblemDetails | None:
    """
    Args:
        registry_resource_id (str):
        body (RequestMCPDiscoveryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MCPDiscovery | ProblemDetails
    """

    return sync_detailed(
        registry_resource_id=registry_resource_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestMCPDiscoveryRequest,
) -> Response[MCPDiscovery | ProblemDetails]:
    """
    Args:
        registry_resource_id (str):
        body (RequestMCPDiscoveryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MCPDiscovery | ProblemDetails]
    """

    kwargs = _get_kwargs(
        registry_resource_id=registry_resource_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestMCPDiscoveryRequest,
) -> MCPDiscovery | ProblemDetails | None:
    """
    Args:
        registry_resource_id (str):
        body (RequestMCPDiscoveryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MCPDiscovery | ProblemDetails
    """

    return (
        await asyncio_detailed(
            registry_resource_id=registry_resource_id,
            client=client,
            body=body,
        )
    ).parsed
