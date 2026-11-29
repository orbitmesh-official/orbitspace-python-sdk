import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_usage_ledger_entries_response import ListUsageLedgerEntriesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_agent_version_id: str | Unset = UNSET,
    filter_provider_registry_version_id: str | Unset = UNSET,
    filter_reporter_identity_id: str | Unset = UNSET,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_source: str | Unset = UNSET,
    filter_metering_point: str | Unset = UNSET,
    filter_resource_type: str | Unset = UNSET,
    filter_resource_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["filter.run_id"] = filter_run_id

    params["filter.task_id"] = filter_task_id

    params["filter.agent_version_id"] = filter_agent_version_id

    params["filter.provider_registry_version_id"] = filter_provider_registry_version_id

    params["filter.reporter_identity_id"] = filter_reporter_identity_id

    json_filter_start_time: str | Unset = UNSET
    if not isinstance(filter_start_time, Unset):
        json_filter_start_time = filter_start_time.isoformat()
    params["filter.start_time"] = json_filter_start_time

    json_filter_end_time: str | Unset = UNSET
    if not isinstance(filter_end_time, Unset):
        json_filter_end_time = filter_end_time.isoformat()
    params["filter.end_time"] = json_filter_end_time

    params["filter.source"] = filter_source

    params["filter.metering_point"] = filter_metering_point

    params["filter.resource_type"] = filter_resource_type

    params["filter.resource_id"] = filter_resource_id

    params["page_size"] = page_size

    params["page_token"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/usage/ledger",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListUsageLedgerEntriesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListUsageLedgerEntriesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListUsageLedgerEntriesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_agent_version_id: str | Unset = UNSET,
    filter_provider_registry_version_id: str | Unset = UNSET,
    filter_reporter_identity_id: str | Unset = UNSET,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_source: str | Unset = UNSET,
    filter_metering_point: str | Unset = UNSET,
    filter_resource_type: str | Unset = UNSET,
    filter_resource_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListUsageLedgerEntriesResponse | ProblemDetails]:
    """
    Args:
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_agent_version_id (str | Unset):
        filter_provider_registry_version_id (str | Unset):
        filter_reporter_identity_id (str | Unset):
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_source (str | Unset):
        filter_metering_point (str | Unset):
        filter_resource_type (str | Unset):
        filter_resource_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListUsageLedgerEntriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        filter_run_id=filter_run_id,
        filter_task_id=filter_task_id,
        filter_agent_version_id=filter_agent_version_id,
        filter_provider_registry_version_id=filter_provider_registry_version_id,
        filter_reporter_identity_id=filter_reporter_identity_id,
        filter_start_time=filter_start_time,
        filter_end_time=filter_end_time,
        filter_source=filter_source,
        filter_metering_point=filter_metering_point,
        filter_resource_type=filter_resource_type,
        filter_resource_id=filter_resource_id,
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
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_agent_version_id: str | Unset = UNSET,
    filter_provider_registry_version_id: str | Unset = UNSET,
    filter_reporter_identity_id: str | Unset = UNSET,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_source: str | Unset = UNSET,
    filter_metering_point: str | Unset = UNSET,
    filter_resource_type: str | Unset = UNSET,
    filter_resource_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListUsageLedgerEntriesResponse | ProblemDetails | None:
    """
    Args:
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_agent_version_id (str | Unset):
        filter_provider_registry_version_id (str | Unset):
        filter_reporter_identity_id (str | Unset):
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_source (str | Unset):
        filter_metering_point (str | Unset):
        filter_resource_type (str | Unset):
        filter_resource_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListUsageLedgerEntriesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        filter_run_id=filter_run_id,
        filter_task_id=filter_task_id,
        filter_agent_version_id=filter_agent_version_id,
        filter_provider_registry_version_id=filter_provider_registry_version_id,
        filter_reporter_identity_id=filter_reporter_identity_id,
        filter_start_time=filter_start_time,
        filter_end_time=filter_end_time,
        filter_source=filter_source,
        filter_metering_point=filter_metering_point,
        filter_resource_type=filter_resource_type,
        filter_resource_id=filter_resource_id,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_agent_version_id: str | Unset = UNSET,
    filter_provider_registry_version_id: str | Unset = UNSET,
    filter_reporter_identity_id: str | Unset = UNSET,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_source: str | Unset = UNSET,
    filter_metering_point: str | Unset = UNSET,
    filter_resource_type: str | Unset = UNSET,
    filter_resource_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListUsageLedgerEntriesResponse | ProblemDetails]:
    """
    Args:
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_agent_version_id (str | Unset):
        filter_provider_registry_version_id (str | Unset):
        filter_reporter_identity_id (str | Unset):
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_source (str | Unset):
        filter_metering_point (str | Unset):
        filter_resource_type (str | Unset):
        filter_resource_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListUsageLedgerEntriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        filter_run_id=filter_run_id,
        filter_task_id=filter_task_id,
        filter_agent_version_id=filter_agent_version_id,
        filter_provider_registry_version_id=filter_provider_registry_version_id,
        filter_reporter_identity_id=filter_reporter_identity_id,
        filter_start_time=filter_start_time,
        filter_end_time=filter_end_time,
        filter_source=filter_source,
        filter_metering_point=filter_metering_point,
        filter_resource_type=filter_resource_type,
        filter_resource_id=filter_resource_id,
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filter_run_id: str | Unset = UNSET,
    filter_task_id: str | Unset = UNSET,
    filter_agent_version_id: str | Unset = UNSET,
    filter_provider_registry_version_id: str | Unset = UNSET,
    filter_reporter_identity_id: str | Unset = UNSET,
    filter_start_time: datetime.datetime | Unset = UNSET,
    filter_end_time: datetime.datetime | Unset = UNSET,
    filter_source: str | Unset = UNSET,
    filter_metering_point: str | Unset = UNSET,
    filter_resource_type: str | Unset = UNSET,
    filter_resource_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListUsageLedgerEntriesResponse | ProblemDetails | None:
    """
    Args:
        filter_run_id (str | Unset):
        filter_task_id (str | Unset):
        filter_agent_version_id (str | Unset):
        filter_provider_registry_version_id (str | Unset):
        filter_reporter_identity_id (str | Unset):
        filter_start_time (datetime.datetime | Unset):
        filter_end_time (datetime.datetime | Unset):
        filter_source (str | Unset):
        filter_metering_point (str | Unset):
        filter_resource_type (str | Unset):
        filter_resource_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListUsageLedgerEntriesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            filter_run_id=filter_run_id,
            filter_task_id=filter_task_id,
            filter_agent_version_id=filter_agent_version_id,
            filter_provider_registry_version_id=filter_provider_registry_version_id,
            filter_reporter_identity_id=filter_reporter_identity_id,
            filter_start_time=filter_start_time,
            filter_end_time=filter_end_time,
            filter_source=filter_source,
            filter_metering_point=filter_metering_point,
            filter_resource_type=filter_resource_type,
            filter_resource_id=filter_resource_id,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
