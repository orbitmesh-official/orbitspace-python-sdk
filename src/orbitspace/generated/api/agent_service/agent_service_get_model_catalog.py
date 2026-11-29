from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.model_catalog import ModelCatalog
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_version_id: str,
    *,
    refresh: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["refresh"] = refresh

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agent-versions/{agent_version_id}/model-catalog".format(
            agent_version_id=quote(str(agent_version_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ModelCatalog | ProblemDetails:
    if response.status_code == 200:
        response_200 = ModelCatalog.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ModelCatalog | ProblemDetails]:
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
    refresh: bool | Unset = UNSET,
) -> Response[ModelCatalog | ProblemDetails]:
    """GetModelCatalog discovers the models and reasoning efforts currently
     advertised by the provider selected by an immutable Agent Version.

    Args:
        agent_version_id (str):
        refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelCatalog | ProblemDetails]
    """

    kwargs = _get_kwargs(
        agent_version_id=agent_version_id,
        refresh=refresh,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = UNSET,
) -> ModelCatalog | ProblemDetails | None:
    """GetModelCatalog discovers the models and reasoning efforts currently
     advertised by the provider selected by an immutable Agent Version.

    Args:
        agent_version_id (str):
        refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelCatalog | ProblemDetails
    """

    return sync_detailed(
        agent_version_id=agent_version_id,
        client=client,
        refresh=refresh,
    ).parsed


async def asyncio_detailed(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = UNSET,
) -> Response[ModelCatalog | ProblemDetails]:
    """GetModelCatalog discovers the models and reasoning efforts currently
     advertised by the provider selected by an immutable Agent Version.

    Args:
        agent_version_id (str):
        refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ModelCatalog | ProblemDetails]
    """

    kwargs = _get_kwargs(
        agent_version_id=agent_version_id,
        refresh=refresh,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_version_id: str,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = UNSET,
) -> ModelCatalog | ProblemDetails | None:
    """GetModelCatalog discovers the models and reasoning efforts currently
     advertised by the provider selected by an immutable Agent Version.

    Args:
        agent_version_id (str):
        refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ModelCatalog | ProblemDetails
    """

    return (
        await asyncio_detailed(
            agent_version_id=agent_version_id,
            client=client,
            refresh=refresh,
        )
    ).parsed
