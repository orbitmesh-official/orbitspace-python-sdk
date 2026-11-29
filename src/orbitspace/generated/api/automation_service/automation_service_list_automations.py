from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_automations_response import ListAutomationsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    source_id: str,
    *,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_inactive"] = include_inactive

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["status_filter"] = status_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/automation-sources/{source_id}/automations".format(
            source_id=quote(str(source_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListAutomationsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListAutomationsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListAutomationsResponse | ProblemDetails]:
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
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
) -> Response[ListAutomationsResponse | ProblemDetails]:
    """
    Args:
        source_id (str):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAutomationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        include_inactive=include_inactive,
        page_size=page_size,
        page_token=page_token,
        status_filter=status_filter,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
) -> ListAutomationsResponse | ProblemDetails | None:
    """
    Args:
        source_id (str):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAutomationsResponse | ProblemDetails
    """

    return sync_detailed(
        source_id=source_id,
        client=client,
        include_inactive=include_inactive,
        page_size=page_size,
        page_token=page_token,
        status_filter=status_filter,
    ).parsed


async def asyncio_detailed(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
) -> Response[ListAutomationsResponse | ProblemDetails]:
    """
    Args:
        source_id (str):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAutomationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        include_inactive=include_inactive,
        page_size=page_size,
        page_token=page_token,
        status_filter=status_filter,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: str,
    *,
    client: AuthenticatedClient | Client,
    include_inactive: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
) -> ListAutomationsResponse | ProblemDetails | None:
    """
    Args:
        source_id (str):
        include_inactive (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAutomationsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            source_id=source_id,
            client=client,
            include_inactive=include_inactive,
            page_size=page_size,
            page_token=page_token,
            status_filter=status_filter,
        )
    ).parsed
