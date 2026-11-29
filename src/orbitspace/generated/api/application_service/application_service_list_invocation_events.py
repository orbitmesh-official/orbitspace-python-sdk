from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_invocation_events_response import ListInvocationEventsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invocation_id: str,
    *,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after_sequence"] = after_sequence

    params["page_size"] = page_size

    params["tail"] = tail

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/invocations/{invocation_id}/events".format(
            invocation_id=quote(str(invocation_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListInvocationEventsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListInvocationEventsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListInvocationEventsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invocation_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> Response[ListInvocationEventsResponse | ProblemDetails]:
    """
    Args:
        invocation_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListInvocationEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        invocation_id=invocation_id,
        after_sequence=after_sequence,
        page_size=page_size,
        tail=tail,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invocation_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> ListInvocationEventsResponse | ProblemDetails | None:
    """
    Args:
        invocation_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListInvocationEventsResponse | ProblemDetails
    """

    return sync_detailed(
        invocation_id=invocation_id,
        client=client,
        after_sequence=after_sequence,
        page_size=page_size,
        tail=tail,
    ).parsed


async def asyncio_detailed(
    invocation_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> Response[ListInvocationEventsResponse | ProblemDetails]:
    """
    Args:
        invocation_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListInvocationEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        invocation_id=invocation_id,
        after_sequence=after_sequence,
        page_size=page_size,
        tail=tail,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invocation_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> ListInvocationEventsResponse | ProblemDetails | None:
    """
    Args:
        invocation_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListInvocationEventsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            invocation_id=invocation_id,
            client=client,
            after_sequence=after_sequence,
            page_size=page_size,
            tail=tail,
        )
    ).parsed
