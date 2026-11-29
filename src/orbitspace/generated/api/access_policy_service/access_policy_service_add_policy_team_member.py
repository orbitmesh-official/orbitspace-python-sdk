from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.add_policy_team_member_request import AddPolicyTeamMemberRequest
from ...models.policy_team_member import PolicyTeamMember
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    team_scope_id: str,
    identity_id: str,
    *,
    body: AddPolicyTeamMemberRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/policy-scopes/{team_scope_id}/members/{identity_id}".format(
            team_scope_id=quote(str(team_scope_id), safe=""),
            identity_id=quote(str(identity_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PolicyTeamMember | ProblemDetails:
    if response.status_code == 200:
        response_200 = PolicyTeamMember.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PolicyTeamMember | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    team_scope_id: str,
    identity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddPolicyTeamMemberRequest,
) -> Response[PolicyTeamMember | ProblemDetails]:
    """
    Args:
        team_scope_id (str):
        identity_id (str):
        body (AddPolicyTeamMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyTeamMember | ProblemDetails]
    """

    kwargs = _get_kwargs(
        team_scope_id=team_scope_id,
        identity_id=identity_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_scope_id: str,
    identity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddPolicyTeamMemberRequest,
) -> PolicyTeamMember | ProblemDetails | None:
    """
    Args:
        team_scope_id (str):
        identity_id (str):
        body (AddPolicyTeamMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyTeamMember | ProblemDetails
    """

    return sync_detailed(
        team_scope_id=team_scope_id,
        identity_id=identity_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    team_scope_id: str,
    identity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddPolicyTeamMemberRequest,
) -> Response[PolicyTeamMember | ProblemDetails]:
    """
    Args:
        team_scope_id (str):
        identity_id (str):
        body (AddPolicyTeamMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyTeamMember | ProblemDetails]
    """

    kwargs = _get_kwargs(
        team_scope_id=team_scope_id,
        identity_id=identity_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_scope_id: str,
    identity_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddPolicyTeamMemberRequest,
) -> PolicyTeamMember | ProblemDetails | None:
    """
    Args:
        team_scope_id (str):
        identity_id (str):
        body (AddPolicyTeamMemberRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyTeamMember | ProblemDetails
    """

    return (
        await asyncio_detailed(
            team_scope_id=team_scope_id,
            identity_id=identity_id,
            client=client,
            body=body,
        )
    ).parsed
