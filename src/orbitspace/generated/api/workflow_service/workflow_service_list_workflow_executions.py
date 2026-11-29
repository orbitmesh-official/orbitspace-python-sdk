from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_workflow_executions_response import ListWorkflowExecutionsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
    summary_only: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["status"] = status

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["status_group"] = status_group

    params["query"] = query

    params["summary_only"] = summary_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workflow-executions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWorkflowExecutionsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListWorkflowExecutionsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWorkflowExecutionsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
    summary_only: bool | Unset = UNSET,
) -> Response[ListWorkflowExecutionsResponse | ProblemDetails]:
    """
    Args:
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_group (str | Unset):
        query (str | Unset):
        summary_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkflowExecutionsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        status=status,
        page_size=page_size,
        page_token=page_token,
        status_group=status_group,
        query=query,
        summary_only=summary_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
    summary_only: bool | Unset = UNSET,
) -> ListWorkflowExecutionsResponse | ProblemDetails | None:
    """
    Args:
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_group (str | Unset):
        query (str | Unset):
        summary_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkflowExecutionsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        status=status,
        page_size=page_size,
        page_token=page_token,
        status_group=status_group,
        query=query,
        summary_only=summary_only,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
    summary_only: bool | Unset = UNSET,
) -> Response[ListWorkflowExecutionsResponse | ProblemDetails]:
    """
    Args:
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_group (str | Unset):
        query (str | Unset):
        summary_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWorkflowExecutionsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        status=status,
        page_size=page_size,
        page_token=page_token,
        status_group=status_group,
        query=query,
        summary_only=summary_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
    summary_only: bool | Unset = UNSET,
) -> ListWorkflowExecutionsResponse | ProblemDetails | None:
    """
    Args:
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status_group (str | Unset):
        query (str | Unset):
        summary_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWorkflowExecutionsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            page_size=page_size,
            page_token=page_token,
            status_group=status_group,
            query=query,
            summary_only=summary_only,
        )
    ).parsed
