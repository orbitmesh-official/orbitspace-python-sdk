from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.effective_memory_runtime_policy import EffectiveMemoryRuntimePolicy
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["execution.run_id"] = execution_run_id

    params["execution.worker_id"] = execution_worker_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/memory-runtime-policy/effective",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EffectiveMemoryRuntimePolicy | ProblemDetails:
    if response.status_code == 200:
        response_200 = EffectiveMemoryRuntimePolicy.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EffectiveMemoryRuntimePolicy | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> Response[EffectiveMemoryRuntimePolicy | ProblemDetails]:
    """
    Args:
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EffectiveMemoryRuntimePolicy | ProblemDetails]
    """

    kwargs = _get_kwargs(
        execution_run_id=execution_run_id,
        execution_worker_id=execution_worker_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> EffectiveMemoryRuntimePolicy | ProblemDetails | None:
    """
    Args:
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EffectiveMemoryRuntimePolicy | ProblemDetails
    """

    return sync_detailed(
        client=client,
        execution_run_id=execution_run_id,
        execution_worker_id=execution_worker_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> Response[EffectiveMemoryRuntimePolicy | ProblemDetails]:
    """
    Args:
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EffectiveMemoryRuntimePolicy | ProblemDetails]
    """

    kwargs = _get_kwargs(
        execution_run_id=execution_run_id,
        execution_worker_id=execution_worker_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> EffectiveMemoryRuntimePolicy | ProblemDetails | None:
    """
    Args:
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EffectiveMemoryRuntimePolicy | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            execution_run_id=execution_run_id,
            execution_worker_id=execution_worker_id,
        )
    ).parsed
