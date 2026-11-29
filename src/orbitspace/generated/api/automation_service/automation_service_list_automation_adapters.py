from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_automation_adapters_response import ListAutomationAdaptersResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    policy_scope_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["policy_scope_id"] = policy_scope_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/automation-adapters",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListAutomationAdaptersResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListAutomationAdaptersResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListAutomationAdaptersResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
) -> Response[ListAutomationAdaptersResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAutomationAdaptersResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
) -> ListAutomationAdaptersResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAutomationAdaptersResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        policy_scope_id=policy_scope_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
) -> Response[ListAutomationAdaptersResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAutomationAdaptersResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
) -> ListAutomationAdaptersResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAutomationAdaptersResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            policy_scope_id=policy_scope_id,
        )
    ).parsed
