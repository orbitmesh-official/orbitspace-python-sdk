from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_source_repositories_response import ListSourceRepositoriesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    connection_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["connection_id"] = connection_id

    params["policy_scope_id"] = policy_scope_id

    params["include_archived"] = include_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/source-control/repositories",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListSourceRepositoriesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListSourceRepositoriesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListSourceRepositoriesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    connection_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
) -> Response[ListSourceRepositoriesResponse | ProblemDetails]:
    """
    Args:
        connection_id (str | Unset):
        policy_scope_id (str | Unset):
        include_archived (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSourceRepositoriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        policy_scope_id=policy_scope_id,
        include_archived=include_archived,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    connection_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
) -> ListSourceRepositoriesResponse | ProblemDetails | None:
    """
    Args:
        connection_id (str | Unset):
        policy_scope_id (str | Unset):
        include_archived (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSourceRepositoriesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        connection_id=connection_id,
        policy_scope_id=policy_scope_id,
        include_archived=include_archived,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    connection_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
) -> Response[ListSourceRepositoriesResponse | ProblemDetails]:
    """
    Args:
        connection_id (str | Unset):
        policy_scope_id (str | Unset):
        include_archived (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSourceRepositoriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        policy_scope_id=policy_scope_id,
        include_archived=include_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    connection_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_archived: bool | Unset = UNSET,
) -> ListSourceRepositoriesResponse | ProblemDetails | None:
    """
    Args:
        connection_id (str | Unset):
        policy_scope_id (str | Unset):
        include_archived (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSourceRepositoriesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            connection_id=connection_id,
            policy_scope_id=policy_scope_id,
            include_archived=include_archived,
        )
    ).parsed
