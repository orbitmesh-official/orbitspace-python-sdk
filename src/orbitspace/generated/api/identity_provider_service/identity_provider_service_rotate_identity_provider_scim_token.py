from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.rotate_identity_provider_scim_token_request import (
    RotateIdentityProviderSCIMTokenRequest,
)
from ...models.rotate_identity_provider_scim_token_response import (
    RotateIdentityProviderSCIMTokenResponse,
)
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: RotateIdentityProviderSCIMTokenRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/identity-providers/{id}:rotate-scim-token".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | RotateIdentityProviderSCIMTokenResponse:
    if response.status_code == 200:
        response_200 = RotateIdentityProviderSCIMTokenResponse.from_dict(
            response.json()
        )

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProblemDetails | RotateIdentityProviderSCIMTokenResponse]:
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
    body: RotateIdentityProviderSCIMTokenRequest,
) -> Response[ProblemDetails | RotateIdentityProviderSCIMTokenResponse]:
    """
    Args:
        id (str):
        body (RotateIdentityProviderSCIMTokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RotateIdentityProviderSCIMTokenResponse]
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
    body: RotateIdentityProviderSCIMTokenRequest,
) -> ProblemDetails | RotateIdentityProviderSCIMTokenResponse | None:
    """
    Args:
        id (str):
        body (RotateIdentityProviderSCIMTokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RotateIdentityProviderSCIMTokenResponse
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
    body: RotateIdentityProviderSCIMTokenRequest,
) -> Response[ProblemDetails | RotateIdentityProviderSCIMTokenResponse]:
    """
    Args:
        id (str):
        body (RotateIdentityProviderSCIMTokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RotateIdentityProviderSCIMTokenResponse]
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
    body: RotateIdentityProviderSCIMTokenRequest,
) -> ProblemDetails | RotateIdentityProviderSCIMTokenResponse | None:
    """
    Args:
        id (str):
        body (RotateIdentityProviderSCIMTokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RotateIdentityProviderSCIMTokenResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
