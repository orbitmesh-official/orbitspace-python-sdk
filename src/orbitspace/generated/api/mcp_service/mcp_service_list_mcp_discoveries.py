from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_mcp_discoveries_response import ListMCPDiscoveriesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    registry_resource_id: str,
    *,
    registry_version_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["registry_version_id"] = registry_version_id

    params["page_size"] = page_size

    params["page_token"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mcp-servers/{registry_resource_id}/discoveries".format(
            registry_resource_id=quote(str(registry_resource_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListMCPDiscoveriesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListMCPDiscoveriesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListMCPDiscoveriesResponse | ProblemDetails]:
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
    registry_version_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListMCPDiscoveriesResponse | ProblemDetails]:
    """
    Args:
        registry_resource_id (str):
        registry_version_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMCPDiscoveriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        registry_resource_id=registry_resource_id,
        registry_version_id=registry_version_id,
        page_size=page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    registry_version_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListMCPDiscoveriesResponse | ProblemDetails | None:
    """
    Args:
        registry_resource_id (str):
        registry_version_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMCPDiscoveriesResponse | ProblemDetails
    """

    return sync_detailed(
        registry_resource_id=registry_resource_id,
        client=client,
        registry_version_id=registry_version_id,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    registry_version_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListMCPDiscoveriesResponse | ProblemDetails]:
    """
    Args:
        registry_resource_id (str):
        registry_version_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMCPDiscoveriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        registry_resource_id=registry_resource_id,
        registry_version_id=registry_version_id,
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    registry_resource_id: str,
    *,
    client: AuthenticatedClient | Client,
    registry_version_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListMCPDiscoveriesResponse | ProblemDetails | None:
    """
    Args:
        registry_resource_id (str):
        registry_version_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMCPDiscoveriesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            registry_resource_id=registry_resource_id,
            client=client,
            registry_version_id=registry_version_id,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
