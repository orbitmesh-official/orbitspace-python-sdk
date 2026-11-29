from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_registry_resources_response import ListRegistryResourcesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    kind: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    include_global: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["kind"] = kind

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["include_archived"] = include_archived

    params["include_global"] = include_global

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/registry/resources",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListRegistryResourcesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListRegistryResourcesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListRegistryResourcesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    include_global: bool | Unset = UNSET,
) -> Response[ListRegistryResourcesResponse | ProblemDetails]:
    """
    Args:
        kind (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        include_archived (bool | Unset):
        include_global (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListRegistryResourcesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        kind=kind,
        page_size=page_size,
        page_token=page_token,
        include_archived=include_archived,
        include_global=include_global,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    include_global: bool | Unset = UNSET,
) -> ListRegistryResourcesResponse | ProblemDetails | None:
    """
    Args:
        kind (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        include_archived (bool | Unset):
        include_global (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListRegistryResourcesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        kind=kind,
        page_size=page_size,
        page_token=page_token,
        include_archived=include_archived,
        include_global=include_global,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    include_global: bool | Unset = UNSET,
) -> Response[ListRegistryResourcesResponse | ProblemDetails]:
    """
    Args:
        kind (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        include_archived (bool | Unset):
        include_global (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListRegistryResourcesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        kind=kind,
        page_size=page_size,
        page_token=page_token,
        include_archived=include_archived,
        include_global=include_global,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
    include_global: bool | Unset = UNSET,
) -> ListRegistryResourcesResponse | ProblemDetails | None:
    """
    Args:
        kind (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        include_archived (bool | Unset):
        include_global (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListRegistryResourcesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            page_size=page_size,
            page_token=page_token,
            include_archived=include_archived,
            include_global=include_global,
        )
    ).parsed
