import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_model_financial_entries_response import (
    ListModelFinancialEntriesResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_model_allocation_id: str | Unset = UNSET,
    filter_currency: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_filter_start_time: str | Unset = UNSET
    if not isinstance(filter_start_time, Unset):
        json_filter_start_time = filter_start_time.isoformat()
    params["filter.start_time"] = json_filter_start_time

    json_filter_end_time: str | Unset = UNSET
    if not isinstance(filter_end_time, Unset):
        json_filter_end_time = filter_end_time.isoformat()
    params["filter.end_time"] = json_filter_end_time

    params["filter.run_id"] = filter_run_id

    params["filter.task_id"] = filter_task_id

    params["filter.model_allocation_id"] = filter_model_allocation_id

    params["filter.currency"] = filter_currency

    params["page_size"] = page_size

    params["page_token"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/usage/model-financials/entries",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListModelFinancialEntriesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListModelFinancialEntriesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListModelFinancialEntriesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_model_allocation_id: str | Unset = UNSET,
    filter_currency: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListModelFinancialEntriesResponse | ProblemDetails]:
    """
    Args:
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_model_allocation_id (str | Unset):
        filter_currency (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListModelFinancialEntriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        filter_start_time=filter_start_time,
        filter_end_time=filter_end_time,
        filter_run_id=filter_run_id,
        filter_task_id=filter_task_id,
        filter_model_allocation_id=filter_model_allocation_id,
        filter_currency=filter_currency,
        page_size=page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_model_allocation_id: str | Unset = UNSET,
    filter_currency: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListModelFinancialEntriesResponse | ProblemDetails | None:
    """
    Args:
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_model_allocation_id (str | Unset):
        filter_currency (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListModelFinancialEntriesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        filter_start_time=filter_start_time,
        filter_end_time=filter_end_time,
        filter_run_id=filter_run_id,
        filter_task_id=filter_task_id,
        filter_model_allocation_id=filter_model_allocation_id,
        filter_currency=filter_currency,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_model_allocation_id: str | Unset = UNSET,
    filter_currency: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListModelFinancialEntriesResponse | ProblemDetails]:
    """
    Args:
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_model_allocation_id (str | Unset):
        filter_currency (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListModelFinancialEntriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        filter_start_time=filter_start_time,
        filter_end_time=filter_end_time,
        filter_run_id=filter_run_id,
        filter_task_id=filter_task_id,
        filter_model_allocation_id=filter_model_allocation_id,
        filter_currency=filter_currency,
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_model_allocation_id: str | Unset = UNSET,
    filter_currency: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListModelFinancialEntriesResponse | ProblemDetails | None:
    """
    Args:
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_model_allocation_id (str | Unset):
        filter_currency (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListModelFinancialEntriesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            filter_start_time=filter_start_time,
            filter_end_time=filter_end_time,
            filter_run_id=filter_run_id,
            filter_task_id=filter_task_id,
            filter_model_allocation_id=filter_model_allocation_id,
            filter_currency=filter_currency,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
