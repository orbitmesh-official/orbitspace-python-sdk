from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_task_model_financials_request import ListTaskModelFinancialsRequest
from ...models.list_task_model_financials_response import (
    ListTaskModelFinancialsResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    *,
    body: ListTaskModelFinancialsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/usage/task-model-financials:query",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListTaskModelFinancialsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListTaskModelFinancialsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListTaskModelFinancialsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ListTaskModelFinancialsRequest,
) -> Response[ListTaskModelFinancialsResponse | ProblemDetails]:
    """
    Args:
        body (ListTaskModelFinancialsRequest): At most 100 unique Tasks from the authenticated
            tenant. Only tenant charges
             are returned; supplier costs never enter tenant Task/Chat projections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListTaskModelFinancialsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ListTaskModelFinancialsRequest,
) -> ListTaskModelFinancialsResponse | ProblemDetails | None:
    """
    Args:
        body (ListTaskModelFinancialsRequest): At most 100 unique Tasks from the authenticated
            tenant. Only tenant charges
             are returned; supplier costs never enter tenant Task/Chat projections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListTaskModelFinancialsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ListTaskModelFinancialsRequest,
) -> Response[ListTaskModelFinancialsResponse | ProblemDetails]:
    """
    Args:
        body (ListTaskModelFinancialsRequest): At most 100 unique Tasks from the authenticated
            tenant. Only tenant charges
             are returned; supplier costs never enter tenant Task/Chat projections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListTaskModelFinancialsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ListTaskModelFinancialsRequest,
) -> ListTaskModelFinancialsResponse | ProblemDetails | None:
    """
    Args:
        body (ListTaskModelFinancialsRequest): At most 100 unique Tasks from the authenticated
            tenant. Only tenant charges
             are returned; supplier costs never enter tenant Task/Chat projections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListTaskModelFinancialsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
