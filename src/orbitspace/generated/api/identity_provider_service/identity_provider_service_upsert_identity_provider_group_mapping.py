from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.identity_provider_group_mapping import IdentityProviderGroupMapping
from ...models.problem_details import ProblemDetails
from ...models.upsert_identity_provider_group_mapping_request import (
    UpsertIdentityProviderGroupMappingRequest,
)
from ...types import Response


def _get_kwargs(
    provider_id: str,
    *,
    body: UpsertIdentityProviderGroupMappingRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/identity-providers/{provider_id}/group-mappings".format(
            provider_id=quote(str(provider_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> IdentityProviderGroupMapping | ProblemDetails:
    if response.status_code == 200:
        response_200 = IdentityProviderGroupMapping.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[IdentityProviderGroupMapping | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIdentityProviderGroupMappingRequest,
) -> Response[IdentityProviderGroupMapping | ProblemDetails]:
    """
    Args:
        provider_id (str):
        body (UpsertIdentityProviderGroupMappingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IdentityProviderGroupMapping | ProblemDetails]
    """

    kwargs = _get_kwargs(
        provider_id=provider_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIdentityProviderGroupMappingRequest,
) -> IdentityProviderGroupMapping | ProblemDetails | None:
    """
    Args:
        provider_id (str):
        body (UpsertIdentityProviderGroupMappingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IdentityProviderGroupMapping | ProblemDetails
    """

    return sync_detailed(
        provider_id=provider_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIdentityProviderGroupMappingRequest,
) -> Response[IdentityProviderGroupMapping | ProblemDetails]:
    """
    Args:
        provider_id (str):
        body (UpsertIdentityProviderGroupMappingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IdentityProviderGroupMapping | ProblemDetails]
    """

    kwargs = _get_kwargs(
        provider_id=provider_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIdentityProviderGroupMappingRequest,
) -> IdentityProviderGroupMapping | ProblemDetails | None:
    """
    Args:
        provider_id (str):
        body (UpsertIdentityProviderGroupMappingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IdentityProviderGroupMapping | ProblemDetails
    """

    return (
        await asyncio_detailed(
            provider_id=provider_id,
            client=client,
            body=body,
        )
    ).parsed
