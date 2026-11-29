from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_source_repository_grants_response import (
    ListSourceRepositoryGrantsResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    repository_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_revoked: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["repository_id"] = repository_id

    params["policy_scope_id"] = policy_scope_id

    params["include_revoked"] = include_revoked

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/source-control/repository-grants",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListSourceRepositoryGrantsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListSourceRepositoryGrantsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListSourceRepositoryGrantsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    repository_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_revoked: bool | Unset = UNSET,
) -> Response[ListSourceRepositoryGrantsResponse | ProblemDetails]:
    """
    Args:
        repository_id (str | Unset):
        policy_scope_id (str | Unset):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSourceRepositoryGrantsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        repository_id=repository_id,
        policy_scope_id=policy_scope_id,
        include_revoked=include_revoked,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    repository_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_revoked: bool | Unset = UNSET,
) -> ListSourceRepositoryGrantsResponse | ProblemDetails | None:
    """
    Args:
        repository_id (str | Unset):
        policy_scope_id (str | Unset):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSourceRepositoryGrantsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        repository_id=repository_id,
        policy_scope_id=policy_scope_id,
        include_revoked=include_revoked,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    repository_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_revoked: bool | Unset = UNSET,
) -> Response[ListSourceRepositoryGrantsResponse | ProblemDetails]:
    """
    Args:
        repository_id (str | Unset):
        policy_scope_id (str | Unset):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSourceRepositoryGrantsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        repository_id=repository_id,
        policy_scope_id=policy_scope_id,
        include_revoked=include_revoked,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    repository_id: str | Unset = UNSET,
    policy_scope_id: str | Unset = UNSET,
    include_revoked: bool | Unset = UNSET,
) -> ListSourceRepositoryGrantsResponse | ProblemDetails | None:
    """
    Args:
        repository_id (str | Unset):
        policy_scope_id (str | Unset):
        include_revoked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSourceRepositoryGrantsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            repository_id=repository_id,
            policy_scope_id=policy_scope_id,
            include_revoked=include_revoked,
        )
    ).parsed
