from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.model_connection_test_result import ModelConnectionTestResult
from ...models.problem_details import ProblemDetails
from ...models.test_model_allocation_request import TestModelAllocationRequest
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: TestModelAllocationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/model-allocations/{id}:test".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ModelConnectionTestResult | ProblemDetails:
    if response.status_code == 200:
        response_200 = ModelConnectionTestResult.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ModelConnectionTestResult | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TestModelAllocationRequest,
) -> Response[ModelConnectionTestResult | ProblemDetails]:
    """One explicit, bounded inference request using the saved tenant credential.
     Tests API connectivity, not Worker/Host readiness or engine compatibility.

    Args:
        id (str):
        body (TestModelAllocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelConnectionTestResult | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TestModelAllocationRequest,
) -> ModelConnectionTestResult | ProblemDetails | None:
    """One explicit, bounded inference request using the saved tenant credential.
     Tests API connectivity, not Worker/Host readiness or engine compatibility.

    Args:
        id (str):
        body (TestModelAllocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelConnectionTestResult | ProblemDetails
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TestModelAllocationRequest,
) -> Response[ModelConnectionTestResult | ProblemDetails]:
    """One explicit, bounded inference request using the saved tenant credential.
     Tests API connectivity, not Worker/Host readiness or engine compatibility.

    Args:
        id (str):
        body (TestModelAllocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelConnectionTestResult | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: TestModelAllocationRequest,
) -> ModelConnectionTestResult | ProblemDetails | None:
    """One explicit, bounded inference request using the saved tenant credential.
     Tests API connectivity, not Worker/Host readiness or engine compatibility.

    Args:
        id (str):
        body (TestModelAllocationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelConnectionTestResult | ProblemDetails
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
