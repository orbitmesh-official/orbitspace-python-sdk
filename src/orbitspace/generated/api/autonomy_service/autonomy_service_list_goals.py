from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_goals_response import ListGoalsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    conversation_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["status"] = status

    params["workspace_id"] = workspace_id

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["conversation_id"] = conversation_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/goals",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListGoalsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListGoalsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListGoalsResponse | ProblemDetails]:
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
    workspace_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    conversation_id: str | Unset = UNSET,
) -> Response[ListGoalsResponse | ProblemDetails]:
    """
    Args:
        status (str | Unset):
        workspace_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        conversation_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGoalsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        status=status,
        workspace_id=workspace_id,
        page_size=page_size,
        page_token=page_token,
        conversation_id=conversation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    conversation_id: str | Unset = UNSET,
) -> ListGoalsResponse | ProblemDetails | None:
    """
    Args:
        status (str | Unset):
        workspace_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        conversation_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGoalsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        status=status,
        workspace_id=workspace_id,
        page_size=page_size,
        page_token=page_token,
        conversation_id=conversation_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    conversation_id: str | Unset = UNSET,
) -> Response[ListGoalsResponse | ProblemDetails]:
    """
    Args:
        status (str | Unset):
        workspace_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        conversation_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGoalsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        status=status,
        workspace_id=workspace_id,
        page_size=page_size,
        page_token=page_token,
        conversation_id=conversation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    workspace_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    conversation_id: str | Unset = UNSET,
) -> ListGoalsResponse | ProblemDetails | None:
    """
    Args:
        status (str | Unset):
        workspace_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        conversation_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGoalsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            workspace_id=workspace_id,
            page_size=page_size,
            page_token=page_token,
            conversation_id=conversation_id,
        )
    ).parsed
