from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_webhook_resources_response import ListWebhookResourcesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    policy_scope_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    query: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["policy_scope_id"] = policy_scope_id

    params["resource_type"] = resource_type

    params["query"] = query

    params["page_size"] = page_size

    params["workspace_id"] = workspace_id

    params["page_token"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/webhook-resources",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWebhookResourcesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWebhookResourcesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWebhookResourcesResponse | ProblemDetails]:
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
    resource_type: str | Unset = UNSET,
    query: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListWebhookResourcesResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):
        resource_type (str | Unset):
        query (str | Unset):
        page_size (int | Unset):
        workspace_id (str | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhookResourcesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
        resource_type=resource_type,
        query=query,
        page_size=page_size,
        workspace_id=workspace_id,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    query: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListWebhookResourcesResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):
        resource_type (str | Unset):
        query (str | Unset):
        page_size (int | Unset):
        workspace_id (str | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhookResourcesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        policy_scope_id=policy_scope_id,
        resource_type=resource_type,
        query=query,
        page_size=page_size,
        workspace_id=workspace_id,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    query: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListWebhookResourcesResponse | ProblemDetails]:
    """
    Args:
        policy_scope_id (str | Unset):
        resource_type (str | Unset):
        query (str | Unset):
        page_size (int | Unset):
        workspace_id (str | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhookResourcesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        policy_scope_id=policy_scope_id,
        resource_type=resource_type,
        query=query,
        page_size=page_size,
        workspace_id=workspace_id,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    policy_scope_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    query: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListWebhookResourcesResponse | ProblemDetails | None:
    """
    Args:
        policy_scope_id (str | Unset):
        resource_type (str | Unset):
        query (str | Unset):
        page_size (int | Unset):
        workspace_id (str | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhookResourcesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            policy_scope_id=policy_scope_id,
            resource_type=resource_type,
            query=query,
            page_size=page_size,
            workspace_id=workspace_id,
            page_token=page_token,
        )
    ).parsed
