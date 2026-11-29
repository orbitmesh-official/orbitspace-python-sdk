from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.mcp_health import MCPHealth
from ...models.problem_details import ProblemDetails
from ...models.update_mcp_health_request import UpdateMCPHealthRequest
from ...types import Response


def _get_kwargs(
    registry_resource_id: str,
    *,
    body: UpdateMCPHealthRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/mcp-servers/{registry_resource_id}/health".format(
            registry_resource_id=quote(str(registry_resource_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MCPHealth | ProblemDetails:
    if response.status_code == 200:
        response_200 = MCPHealth.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MCPHealth | ProblemDetails]:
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
    body: UpdateMCPHealthRequest,
) -> Response[MCPHealth | ProblemDetails]:
    """
    Args:
        registry_resource_id (str):
        body (UpdateMCPHealthRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MCPHealth | ProblemDetails]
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
    body: UpdateMCPHealthRequest,
) -> MCPHealth | ProblemDetails | None:
    """
    Args:
        registry_resource_id (str):
        body (UpdateMCPHealthRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MCPHealth | ProblemDetails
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
    body: UpdateMCPHealthRequest,
) -> Response[MCPHealth | ProblemDetails]:
    """
    Args:
        registry_resource_id (str):
        body (UpdateMCPHealthRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MCPHealth | ProblemDetails]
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
    body: UpdateMCPHealthRequest,
) -> MCPHealth | ProblemDetails | None:
    """
    Args:
        registry_resource_id (str):
        body (UpdateMCPHealthRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MCPHealth | ProblemDetails
    """

    return (
        await asyncio_detailed(
            registry_resource_id=registry_resource_id,
            client=client,
            body=body,
        )
    ).parsed
