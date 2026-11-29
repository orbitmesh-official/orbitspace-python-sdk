from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_remote_a2a_agents_response import ListRemoteA2AAgentsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
    query: str | Unset = UNSET,
    skill: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["include_disabled"] = include_disabled

    params["query"] = query

    params["skill"] = skill

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/a2a/remote-agents",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListRemoteA2AAgentsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListRemoteA2AAgentsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListRemoteA2AAgentsResponse | ProblemDetails]:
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
    query: str | Unset = UNSET,
    skill: str | Unset = UNSET,
) -> Response[ListRemoteA2AAgentsResponse | ProblemDetails]:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):
        query (str | Unset):
        skill (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListRemoteA2AAgentsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        page_token=page_token,
        include_disabled=include_disabled,
        query=query,
        skill=skill,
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
    query: str | Unset = UNSET,
    skill: str | Unset = UNSET,
) -> ListRemoteA2AAgentsResponse | ProblemDetails | None:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):
        query (str | Unset):
        skill (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListRemoteA2AAgentsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        page_size=page_size,
        page_token=page_token,
        include_disabled=include_disabled,
        query=query,
        skill=skill,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
    query: str | Unset = UNSET,
    skill: str | Unset = UNSET,
) -> Response[ListRemoteA2AAgentsResponse | ProblemDetails]:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):
        query (str | Unset):
        skill (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListRemoteA2AAgentsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        page_token=page_token,
        include_disabled=include_disabled,
        query=query,
        skill=skill,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    include_disabled: bool | Unset = UNSET,
    query: str | Unset = UNSET,
    skill: str | Unset = UNSET,
) -> ListRemoteA2AAgentsResponse | ProblemDetails | None:
    """
    Args:
        page_size (int | Unset):
        page_token (str | Unset):
        include_disabled (bool | Unset):
        query (str | Unset):
        skill (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListRemoteA2AAgentsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            page_size=page_size,
            page_token=page_token,
            include_disabled=include_disabled,
            query=query,
            skill=skill,
        )
    ).parsed
