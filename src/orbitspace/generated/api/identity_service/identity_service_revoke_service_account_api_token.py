from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_token import APIToken
from ...models.problem_details import ProblemDetails
from ...models.revoke_service_account_api_token_request import (
    RevokeServiceAccountAPITokenRequest,
)
from ...types import Response


def _get_kwargs(
    identity_id: str,
    token_id: str,
    *,
    body: RevokeServiceAccountAPITokenRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/service-accounts/{identity_id}/api-tokens/{token_id}:revoke".format(
            identity_id=quote(str(identity_id), safe=""),
            token_id=quote(str(token_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIToken | ProblemDetails:
    if response.status_code == 200:
        response_200 = APIToken.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIToken | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    identity_id: str,
    token_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeServiceAccountAPITokenRequest,
) -> Response[APIToken | ProblemDetails]:
    """
    Args:
        identity_id (str):
        token_id (str):
        body (RevokeServiceAccountAPITokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIToken | ProblemDetails]
    """

    kwargs = _get_kwargs(
        identity_id=identity_id,
        token_id=token_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    identity_id: str,
    token_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeServiceAccountAPITokenRequest,
) -> APIToken | ProblemDetails | None:
    """
    Args:
        identity_id (str):
        token_id (str):
        body (RevokeServiceAccountAPITokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIToken | ProblemDetails
    """

    return sync_detailed(
        identity_id=identity_id,
        token_id=token_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    identity_id: str,
    token_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeServiceAccountAPITokenRequest,
) -> Response[APIToken | ProblemDetails]:
    """
    Args:
        identity_id (str):
        token_id (str):
        body (RevokeServiceAccountAPITokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIToken | ProblemDetails]
    """

    kwargs = _get_kwargs(
        identity_id=identity_id,
        token_id=token_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    identity_id: str,
    token_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RevokeServiceAccountAPITokenRequest,
) -> APIToken | ProblemDetails | None:
    """
    Args:
        identity_id (str):
        token_id (str):
        body (RevokeServiceAccountAPITokenRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIToken | ProblemDetails
    """

    return (
        await asyncio_detailed(
            identity_id=identity_id,
            token_id=token_id,
            client=client,
            body=body,
        )
    ).parsed
