from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.list_repository_publications_response import (
    ListRepositoryPublicationsResponse,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace_id: str,
    *,
    run_id: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    task_id: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["run_id"] = run_id

    params["kind"] = kind

    params["status"] = status

    params["page_size"] = page_size

    params["page_token"] = page_token

    params["task_id"] = task_id

    params["status_group"] = status_group

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{workspace_id}/repository-publications".format(
            workspace_id=quote(str(workspace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListRepositoryPublicationsResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = ListRepositoryPublicationsResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListRepositoryPublicationsResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    run_id: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    task_id: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
) -> Response[ListRepositoryPublicationsResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        run_id (str | Unset):
        kind (str | Unset):
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        task_id (str | Unset):
        status_group (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListRepositoryPublicationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        run_id=run_id,
        kind=kind,
        status=status,
        page_size=page_size,
        page_token=page_token,
        task_id=task_id,
        status_group=status_group,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    run_id: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    task_id: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
) -> ListRepositoryPublicationsResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        run_id (str | Unset):
        kind (str | Unset):
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        task_id (str | Unset):
        status_group (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListRepositoryPublicationsResponse | ProblemDetails
    """

    return sync_detailed(
        workspace_id=workspace_id,
        client=client,
        run_id=run_id,
        kind=kind,
        status=status,
        page_size=page_size,
        page_token=page_token,
        task_id=task_id,
        status_group=status_group,
    ).parsed


async def asyncio_detailed(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    run_id: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    task_id: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
) -> Response[ListRepositoryPublicationsResponse | ProblemDetails]:
    """
    Args:
        workspace_id (str):
        run_id (str | Unset):
        kind (str | Unset):
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        task_id (str | Unset):
        status_group (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListRepositoryPublicationsResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        workspace_id=workspace_id,
        run_id=run_id,
        kind=kind,
        status=status,
        page_size=page_size,
        page_token=page_token,
        task_id=task_id,
        status_group=status_group,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace_id: str,
    *,
    client: AuthenticatedClient | Client,
    run_id: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    task_id: str | Unset = UNSET,
    status_group: str | Unset = UNSET,
) -> ListRepositoryPublicationsResponse | ProblemDetails | None:
    """
    Args:
        workspace_id (str):
        run_id (str | Unset):
        kind (str | Unset):
        status (str | Unset):
        page_size (int | Unset):
        page_token (str | Unset):
        task_id (str | Unset):
        status_group (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListRepositoryPublicationsResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            workspace_id=workspace_id,
            client=client,
            run_id=run_id,
            kind=kind,
            status=status,
            page_size=page_size,
            page_token=page_token,
            task_id=task_id,
            status_group=status_group,
        )
    ).parsed
