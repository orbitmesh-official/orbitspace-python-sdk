from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.model_compatibility_report import ModelCompatibilityReport
from ...models.probe_model_compatibility_request import ProbeModelCompatibilityRequest
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    agent_version_id: str,
    *,
    body: ProbeModelCompatibilityRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agent-versions/{agent_version_id}:probe-model-compatibility".format(
            agent_version_id=quote(str(agent_version_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ModelCompatibilityReport | ProblemDetails:
    if response.status_code == 200:
        response_200 = ModelCompatibilityReport.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ModelCompatibilityReport | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProbeModelCompatibilityRequest,
) -> Response[ModelCompatibilityReport | ProblemDetails]:
    """ProbeModelCompatibility performs an explicit, bounded compatibility check
     against the provider route selected by an immutable Agent Version. The
     response contains capabilities only; provider output and credentials are
     never returned to the caller.

    Args:
        agent_version_id (str):
        body (ProbeModelCompatibilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelCompatibilityReport | ProblemDetails]
    """

    kwargs = _get_kwargs(
        agent_version_id=agent_version_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProbeModelCompatibilityRequest,
) -> ModelCompatibilityReport | ProblemDetails | None:
    """ProbeModelCompatibility performs an explicit, bounded compatibility check
     against the provider route selected by an immutable Agent Version. The
     response contains capabilities only; provider output and credentials are
     never returned to the caller.

    Args:
        agent_version_id (str):
        body (ProbeModelCompatibilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelCompatibilityReport | ProblemDetails
    """

    return sync_detailed(
        agent_version_id=agent_version_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProbeModelCompatibilityRequest,
) -> Response[ModelCompatibilityReport | ProblemDetails]:
    """ProbeModelCompatibility performs an explicit, bounded compatibility check
     against the provider route selected by an immutable Agent Version. The
     response contains capabilities only; provider output and credentials are
     never returned to the caller.

    Args:
        agent_version_id (str):
        body (ProbeModelCompatibilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelCompatibilityReport | ProblemDetails]
    """

    kwargs = _get_kwargs(
        agent_version_id=agent_version_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProbeModelCompatibilityRequest,
) -> ModelCompatibilityReport | ProblemDetails | None:
    """ProbeModelCompatibility performs an explicit, bounded compatibility check
     against the provider route selected by an immutable Agent Version. The
     response contains capabilities only; provider output and credentials are
     never returned to the caller.

    Args:
        agent_version_id (str):
        body (ProbeModelCompatibilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelCompatibilityReport | ProblemDetails
    """

    return (
        await asyncio_detailed(
            agent_version_id=agent_version_id,
            client=client,
            body=body,
        )
    ).parsed
