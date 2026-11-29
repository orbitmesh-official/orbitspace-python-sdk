from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_model_allocations_response import ListModelAllocationsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tenant_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["tenant_id"] = tenant_id

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["status"] = status

    params["search"] = search

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/model-allocations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListModelAllocationsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListModelAllocationsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListModelAllocationsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
) -> Response[ListModelAllocationsResponse | ProblemDetails]:
    """
    Args:
        tenant_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListModelAllocationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        page_size=page_size,
        page_token=page_token,
        status=status,
        search=search,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
) -> ListModelAllocationsResponse | ProblemDetails | None:
    """
    Args:
        tenant_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListModelAllocationsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        tenant_id=tenant_id,
        page_size=page_size,
        page_token=page_token,
        status=status,
        search=search,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
) -> Response[ListModelAllocationsResponse | ProblemDetails]:
    """
    Args:
        tenant_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListModelAllocationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        tenant_id=tenant_id,
        page_size=page_size,
        page_token=page_token,
        status=status,
        search=search,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
) -> ListModelAllocationsResponse | ProblemDetails | None:
    """
    Args:
        tenant_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListModelAllocationsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            tenant_id=tenant_id,
            page_size=page_size,
            page_token=page_token,
            status=status,
            search=search,
        )
    ).parsed
