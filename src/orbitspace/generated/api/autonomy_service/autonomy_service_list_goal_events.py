from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_goal_events_response import ListGoalEventsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    goal_id: str,
    *,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after_sequence"] = after_sequence

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/goals/{goal_id}/events".format(
            goal_id=quote(str(goal_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListGoalEventsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListGoalEventsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListGoalEventsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    goal_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[ListGoalEventsResponse | ProblemDetails]:
    """
    Args:
        goal_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGoalEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        goal_id=goal_id,
        after_sequence=after_sequence,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    goal_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> ListGoalEventsResponse | ProblemDetails | None:
    """
    Args:
        goal_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGoalEventsResponse | ProblemDetails
    """

    return sync_detailed(
        goal_id=goal_id,
        client=client,
        after_sequence=after_sequence,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    goal_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[ListGoalEventsResponse | ProblemDetails]:
    """
    Args:
        goal_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGoalEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        goal_id=goal_id,
        after_sequence=after_sequence,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    goal_id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> ListGoalEventsResponse | ProblemDetails | None:
    """
    Args:
        goal_id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGoalEventsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            goal_id=goal_id,
            client=client,
            after_sequence=after_sequence,
            page_size=page_size,
        )
    ).parsed
