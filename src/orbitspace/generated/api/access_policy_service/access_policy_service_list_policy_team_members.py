from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_policy_team_members_response import ListPolicyTeamMembersResponse
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    team_scope_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/policy-scopes/{team_scope_id}/members".format(
            team_scope_id=quote(str(team_scope_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListPolicyTeamMembersResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListPolicyTeamMembersResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListPolicyTeamMembersResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    team_scope_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ListPolicyTeamMembersResponse | ProblemDetails]:
    """
    Args:
        team_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListPolicyTeamMembersResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        team_scope_id=team_scope_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_scope_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ListPolicyTeamMembersResponse | ProblemDetails | None:
    """
    Args:
        team_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListPolicyTeamMembersResponse | ProblemDetails
    """

    return sync_detailed(
        team_scope_id=team_scope_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    team_scope_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ListPolicyTeamMembersResponse | ProblemDetails]:
    """
    Args:
        team_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListPolicyTeamMembersResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        team_scope_id=team_scope_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_scope_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ListPolicyTeamMembersResponse | ProblemDetails | None:
    """
    Args:
        team_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListPolicyTeamMembersResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            team_scope_id=team_scope_id,
            client=client,
        )
    ).parsed
