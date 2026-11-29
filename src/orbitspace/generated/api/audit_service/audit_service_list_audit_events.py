import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_audit_events_response import ListAuditEventsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    identity_id: str | Unset = UNSET,
    action_prefix: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    created_at_from: datetime.datetime | Unset = UNSET,
    created_at_to: datetime.datetime | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["identity_id"] = identity_id

    params["action_prefix"] = action_prefix

    params["resource_type"] = resource_type

    params["resource_id"] = resource_id

    params["outcome"] = outcome

    json_created_at_from: str | Unset = UNSET
    if not isinstance(created_at_from, Unset):
        json_created_at_from = created_at_from.isoformat()
    params["created_at_from"] = json_created_at_from

    json_created_at_to: str | Unset = UNSET
    if not isinstance(created_at_to, Unset):
        json_created_at_to = created_at_to.isoformat()
    params["created_at_to"] = json_created_at_to

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["request_id"] = request_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/audit-events",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListAuditEventsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListAuditEventsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListAuditEventsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    identity_id: str | Unset = UNSET,
    action_prefix: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    created_at_from: datetime.datetime | Unset = UNSET,
    created_at_to: datetime.datetime | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Response[ListAuditEventsResponse | ProblemDetails]:
    """
    Args:
        identity_id (str | Unset):
        action_prefix (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
        outcome (str | Unset):
        created_at_from (datetime.datetime | Unset):
        created_at_to (datetime.datetime | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAuditEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        identity_id=identity_id,
        action_prefix=action_prefix,
        resource_type=resource_type,
        resource_id=resource_id,
        outcome=outcome,
        created_at_from=created_at_from,
        created_at_to=created_at_to,
        page_size=page_size,
        page_token=page_token,
        request_id=request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    identity_id: str | Unset = UNSET,
    action_prefix: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    created_at_from: datetime.datetime | Unset = UNSET,
    created_at_to: datetime.datetime | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> ListAuditEventsResponse | ProblemDetails | None:
    """
    Args:
        identity_id (str | Unset):
        action_prefix (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
        outcome (str | Unset):
        created_at_from (datetime.datetime | Unset):
        created_at_to (datetime.datetime | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAuditEventsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        identity_id=identity_id,
        action_prefix=action_prefix,
        resource_type=resource_type,
        resource_id=resource_id,
        outcome=outcome,
        created_at_from=created_at_from,
        created_at_to=created_at_to,
        page_size=page_size,
        page_token=page_token,
        request_id=request_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    identity_id: str | Unset = UNSET,
    action_prefix: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    created_at_from: datetime.datetime | Unset = UNSET,
    created_at_to: datetime.datetime | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Response[ListAuditEventsResponse | ProblemDetails]:
    """
    Args:
        identity_id (str | Unset):
        action_prefix (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
        outcome (str | Unset):
        created_at_from (datetime.datetime | Unset):
        created_at_to (datetime.datetime | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAuditEventsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        identity_id=identity_id,
        action_prefix=action_prefix,
        resource_type=resource_type,
        resource_id=resource_id,
        outcome=outcome,
        created_at_from=created_at_from,
        created_at_to=created_at_to,
        page_size=page_size,
        page_token=page_token,
        request_id=request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    identity_id: str | Unset = UNSET,
    action_prefix: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    created_at_from: datetime.datetime | Unset = UNSET,
    created_at_to: datetime.datetime | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> ListAuditEventsResponse | ProblemDetails | None:
    """
    Args:
        identity_id (str | Unset):
        action_prefix (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
        outcome (str | Unset):
        created_at_from (datetime.datetime | Unset):
        created_at_to (datetime.datetime | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAuditEventsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            identity_id=identity_id,
            action_prefix=action_prefix,
            resource_type=resource_type,
            resource_id=resource_id,
            outcome=outcome,
            created_at_from=created_at_from,
            created_at_to=created_at_to,
            page_size=page_size,
            page_token=page_token,
            request_id=request_id,
        )
    ).parsed
