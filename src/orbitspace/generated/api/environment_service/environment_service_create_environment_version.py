from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_environment_version_request import CreateEnvironmentVersionRequest
from ...models.environment_version import EnvironmentVersion
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    agent_environment_id: str,
    *,
    body: CreateEnvironmentVersionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/environments/{agent_environment_id}/versions".format(
            agent_environment_id=quote(str(agent_environment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EnvironmentVersion | ProblemDetails:
    if response.status_code == 200:
        response_200 = EnvironmentVersion.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EnvironmentVersion | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_environment_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateEnvironmentVersionRequest,
) -> Response[EnvironmentVersion | ProblemDetails]:
    """
    Args:
        agent_environment_id (str):
        body (CreateEnvironmentVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentVersion | ProblemDetails]
    """

    kwargs = _get_kwargs(
        agent_environment_id=agent_environment_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_environment_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateEnvironmentVersionRequest,
) -> EnvironmentVersion | ProblemDetails | None:
    """
    Args:
        agent_environment_id (str):
        body (CreateEnvironmentVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentVersion | ProblemDetails
    """

    return sync_detailed(
        agent_environment_id=agent_environment_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent_environment_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateEnvironmentVersionRequest,
) -> Response[EnvironmentVersion | ProblemDetails]:
    """
    Args:
        agent_environment_id (str):
        body (CreateEnvironmentVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentVersion | ProblemDetails]
    """

    kwargs = _get_kwargs(
        agent_environment_id=agent_environment_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_environment_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateEnvironmentVersionRequest,
) -> EnvironmentVersion | ProblemDetails | None:
    """
    Args:
        agent_environment_id (str):
        body (CreateEnvironmentVersionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentVersion | ProblemDetails
    """

    return (
        await asyncio_detailed(
            agent_environment_id=agent_environment_id,
            client=client,
            body=body,
        )
    ).parsed
