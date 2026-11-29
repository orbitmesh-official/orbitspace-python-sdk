from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_task_events_response import ListTaskEventsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    task_id: str,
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
        "url": "/api/v1/tasks/{task_id}/events".format(
            task_id=quote(str(task_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListTaskEventsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListTaskEventsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListTaskEventsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    task_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> Response[ListTaskEventsResponse | ProblemDetails]:
    """
    Args:
        task_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListTaskEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        task_id=task_id,
        after_sequence=after_sequence,
        page_size=page_size,
        tail=tail,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    task_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> ListTaskEventsResponse | ProblemDetails | None:
    """
    Args:
        task_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListTaskEventsResponse | ProblemDetails
    """

    return sync_detailed(
        task_id=task_id,
        client=client,
        after_sequence=after_sequence,
        page_size=page_size,
        tail=tail,
    ).parsed


async def asyncio_detailed(
    task_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> Response[ListTaskEventsResponse | ProblemDetails]:
    """
    Args:
        task_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListTaskEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        task_id=task_id,
        after_sequence=after_sequence,
        page_size=page_size,
        tail=tail,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    task_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    tail: bool | Unset = UNSET,
) -> ListTaskEventsResponse | ProblemDetails | None:
    """
    Args:
        task_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):
        tail (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListTaskEventsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            task_id=task_id,
            client=client,
            after_sequence=after_sequence,
            page_size=page_size,
            tail=tail,
        )
    ).parsed
