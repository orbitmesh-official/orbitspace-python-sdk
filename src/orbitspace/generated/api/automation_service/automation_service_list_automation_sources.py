from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_automation_sources_response import ListAutomationSourcesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    policy_scope_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    category: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["policy_scope_id"] = policy_scope_id

    params["include_inactive"] = include_inactive

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["status_filter"] = status_filter

    params["category"] = category

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/automation-sources",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListAutomationSourcesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListAutomationSourcesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListAutomationSourcesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    category: str | Unset = UNSET,
) -> Response[ListAutomationSourcesResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAutomationSourcesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
        include_inactive=include_inactive,
        page_size=page_size,
        page_token=page_token,
        status_filter=status_filter,
        category=category,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    category: str | Unset = UNSET,
) -> ListAutomationSourcesResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAutomationSourcesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        policy_scope_id=policy_scope_id,
        include_inactive=include_inactive,
        page_size=page_size,
        page_token=page_token,
        status_filter=status_filter,
        category=category,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    category: str | Unset = UNSET,
) -> Response[ListAutomationSourcesResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAutomationSourcesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
        include_inactive=include_inactive,
        page_size=page_size,
        page_token=page_token,
        status_filter=status_filter,
        category=category,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    category: str | Unset = UNSET,
) -> ListAutomationSourcesResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAutomationSourcesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            policy_scope_id=policy_scope_id,
            include_inactive=include_inactive,
            page_size=page_size,
            page_token=page_token,
            status_filter=status_filter,
            category=category,
        )
    ).parsed
