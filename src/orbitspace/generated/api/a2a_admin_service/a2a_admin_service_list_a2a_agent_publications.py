from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_a2a_agent_publications_response import (
    ListA2AAgentPublicationsResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["include_disabled"] = include_disabled

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/a2a/agents",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListA2AAgentPublicationsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListA2AAgentPublicationsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListA2AAgentPublicationsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
) -> Response[ListA2AAgentPublicationsResponse | ProblemDetails]:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListA2AAgentPublicationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        page_token=page_token,
        include_disabled=include_disabled,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
) -> ListA2AAgentPublicationsResponse | ProblemDetails | None:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListA2AAgentPublicationsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        page_size=page_size,
        page_token=page_token,
        include_disabled=include_disabled,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
) -> Response[ListA2AAgentPublicationsResponse | ProblemDetails]:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListA2AAgentPublicationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        page_token=page_token,
        include_disabled=include_disabled,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
) -> ListA2AAgentPublicationsResponse | ProblemDetails | None:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListA2AAgentPublicationsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            page_size=page_size,
            page_token=page_token,
            include_disabled=include_disabled,
        )
    ).parsed
