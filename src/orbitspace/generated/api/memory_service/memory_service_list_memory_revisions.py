from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_memories_response import ListMemoriesResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    include_suspicious: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_suspicious"] = include_suspicious

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["execution.run_id"] = execution_run_id

    params["execution.worker_id"] = execution_worker_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/memories/{id}/revisions".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListMemoriesResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListMemoriesResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListMemoriesResponse | ProblemDetails]:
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
    include_suspicious: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> Response[ListMemoriesResponse | ProblemDetails]:
    """
    Args:
        id (str):
        include_suspicious (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMemoriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        include_suspicious=include_suspicious,
        page_size=page_size,
        page_token=page_token,
        execution_run_id=execution_run_id,
        execution_worker_id=execution_worker_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    include_suspicious: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> ListMemoriesResponse | ProblemDetails | None:
    """
    Args:
        id (str):
        include_suspicious (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMemoriesResponse | ProblemDetails
    """

    return sync_detailed(
        id=id,
        client=client,
        include_suspicious=include_suspicious,
        page_size=page_size,
        page_token=page_token,
        execution_run_id=execution_run_id,
        execution_worker_id=execution_worker_id,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    include_suspicious: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> Response[ListMemoriesResponse | ProblemDetails]:
    """
    Args:
        id (str):
        include_suspicious (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMemoriesResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        id=id,
        include_suspicious=include_suspicious,
        page_size=page_size,
        page_token=page_token,
        execution_run_id=execution_run_id,
        execution_worker_id=execution_worker_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    include_suspicious: bool | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    execution_run_id: str | Unset = UNSET,
    execution_worker_id: str | Unset = UNSET,
) -> ListMemoriesResponse | ProblemDetails | None:
    """
    Args:
        id (str):
        include_suspicious (bool | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        execution_run_id (str | Unset):
        execution_worker_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMemoriesResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            include_suspicious=include_suspicious,
            page_size=page_size,
            page_token=page_token,
            execution_run_id=execution_run_id,
            execution_worker_id=execution_worker_id,
        )
    ).parsed
