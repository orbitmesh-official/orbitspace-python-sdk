from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_policy_scopes_response import ListPolicyScopesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    kind: str | Unset = UNSET,
    parent_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["kind"] = kind

    params["parent_id"] = parent_id

    params["status"] = status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/policy-scopes",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListPolicyScopesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListPolicyScopesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListPolicyScopesResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    parent_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
) -> Response[ListPolicyScopesResponse | ProblemDetails]:
    """
    Args:
        kind (str | Unset):
        parent_id (str | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListPolicyScopesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        kind=kind,
        parent_id=parent_id,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    parent_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
) -> ListPolicyScopesResponse | ProblemDetails | None:
    """
    Args:
        kind (str | Unset):
        parent_id (str | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListPolicyScopesResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        kind=kind,
        parent_id=parent_id,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    parent_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
) -> Response[ListPolicyScopesResponse | ProblemDetails]:
    """
    Args:
        kind (str | Unset):
        parent_id (str | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListPolicyScopesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        kind=kind,
        parent_id=parent_id,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    parent_id: str | Unset = UNSET,
    status: str | Unset = UNSET,
) -> ListPolicyScopesResponse | ProblemDetails | None:
    """
    Args:
        kind (str | Unset):
        parent_id (str | Unset):
        status (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListPolicyScopesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            parent_id=parent_id,
            status=status,
        )
    ).parsed
