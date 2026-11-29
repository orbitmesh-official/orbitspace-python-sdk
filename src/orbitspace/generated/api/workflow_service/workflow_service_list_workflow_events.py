from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_workflow_events_response import ListWorkflowEventsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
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
        "url": "/api/v1/workflow-executions/{id}/events".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWorkflowEventsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWorkflowEventsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWorkflowEventsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[ListWorkflowEventsResponse | ProblemDetails]:
    """
    Args:
        id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkflowEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        after_sequence=after_sequence,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> ListWorkflowEventsResponse | ProblemDetails | None:
    """
    Args:
        id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkflowEventsResponse | ProblemDetails
    """

    return sync_detailed(
        id=id,
        client=client,
        after_sequence=after_sequence,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[ListWorkflowEventsResponse | ProblemDetails]:
    """
    Args:
        id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkflowEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        after_sequence=after_sequence,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    after_sequence: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> ListWorkflowEventsResponse | ProblemDetails | None:
    """
    Args:
        id (str):
        after_sequence (str | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkflowEventsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            after_sequence=after_sequence,
            page_size=page_size,
        )
    ).parsed
