from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_artifacts_response import ListArtifactsResponse
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    task_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["task_id"] = task_id

    params["run_id"] = run_id

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["status"] = status

    params["status_group"] = status_group

    params["query"] = query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/artifacts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListArtifactsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListArtifactsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListArtifactsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    task_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
) -> Response[ListArtifactsResponse | ProblemDetails]:
    """
    Args:
        task_id (str | Unset):
        run_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        status_group (str | Unset):
        query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListArtifactsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        task_id=task_id,
        run_id=run_id,
        page_size=page_size,
        page_token=page_token,
        status=status,
        status_group=status_group,
        query=query,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    task_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
) -> ListArtifactsResponse | ProblemDetails | None:
    """
    Args:
        task_id (str | Unset):
        run_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        status_group (str | Unset):
        query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListArtifactsResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        task_id=task_id,
        run_id=run_id,
        page_size=page_size,
        page_token=page_token,
        status=status,
        status_group=status_group,
        query=query,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    task_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
) -> Response[ListArtifactsResponse | ProblemDetails]:
    """
    Args:
        task_id (str | Unset):
        run_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        status_group (str | Unset):
        query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListArtifactsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        task_id=task_id,
        run_id=run_id,
        page_size=page_size,
        page_token=page_token,
        status=status,
        status_group=status_group,
        query=query,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    task_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    status: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
    query: str | Unset = UNSET,
) -> ListArtifactsResponse | ProblemDetails | None:
    """
    Args:
        task_id (str | Unset):
        run_id (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        status (str | Unset):
        status_group (str | Unset):
        query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListArtifactsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            task_id=task_id,
            run_id=run_id,
            page_size=page_size,
            page_token=page_token,
            status=status,
            status_group=status_group,
            query=query,
        )
    ).parsed
