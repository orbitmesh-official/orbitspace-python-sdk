from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.package_skill_bundle_request import PackageSkillBundleRequest
from ...models.package_skill_bundle_response import PackageSkillBundleResponse
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    *,
    body: PackageSkillBundleRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/skills:package",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PackageSkillBundleResponse | ProblemDetails:
    if response.status_code == 200:
        response_200 = PackageSkillBundleResponse.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PackageSkillBundleResponse | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PackageSkillBundleRequest,
) -> Response[PackageSkillBundleResponse | ProblemDetails]:
    """Packages regular files into a validated tenant Skill bundle without
     installing or executing them. Publication uses the existing Registry import.

    Args:
        body (PackageSkillBundleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PackageSkillBundleResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PackageSkillBundleRequest,
) -> PackageSkillBundleResponse | ProblemDetails | None:
    """Packages regular files into a validated tenant Skill bundle without
     installing or executing them. Publication uses the existing Registry import.

    Args:
        body (PackageSkillBundleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PackageSkillBundleResponse | ProblemDetails
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PackageSkillBundleRequest,
) -> Response[PackageSkillBundleResponse | ProblemDetails]:
    """Packages regular files into a validated tenant Skill bundle without
     installing or executing them. Publication uses the existing Registry import.

    Args:
        body (PackageSkillBundleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PackageSkillBundleResponse | ProblemDetails]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PackageSkillBundleRequest,
) -> PackageSkillBundleResponse | ProblemDetails | None:
    """Packages regular files into a validated tenant Skill bundle without
     installing or executing them. Publication uses the existing Registry import.

    Args:
        body (PackageSkillBundleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PackageSkillBundleResponse | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
