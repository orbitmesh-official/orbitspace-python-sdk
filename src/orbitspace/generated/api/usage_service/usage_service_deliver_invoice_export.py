from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.deliver_invoice_export_request import DeliverInvoiceExportRequest
from ...models.invoice_export import InvoiceExport
from ...models.problem_details import ProblemDetails
from ...types import Response


def _get_kwargs(
    invoice_export_id: str,
    *,
    body: DeliverInvoiceExportRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/usage/invoice-exports/{invoice_export_id}:deliver".format(
            invoice_export_id=quote(str(invoice_export_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InvoiceExport | ProblemDetails:
    if response.status_code == 200:
        response_200 = InvoiceExport.from_dict(response.json())

        return response_200

    response_default = ProblemDetails.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InvoiceExport | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeliverInvoiceExportRequest,
) -> Response[InvoiceExport | ProblemDetails]:
    """
    Args:
        invoice_export_id (str):
        body (DeliverInvoiceExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvoiceExport | ProblemDetails]
    """

    kwargs = _get_kwargs(
        invoice_export_id=invoice_export_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeliverInvoiceExportRequest,
) -> InvoiceExport | ProblemDetails | None:
    """
    Args:
        invoice_export_id (str):
        body (DeliverInvoiceExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvoiceExport | ProblemDetails
    """

    return sync_detailed(
        invoice_export_id=invoice_export_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    invoice_export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeliverInvoiceExportRequest,
) -> Response[InvoiceExport | ProblemDetails]:
    """
    Args:
        invoice_export_id (str):
        body (DeliverInvoiceExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvoiceExport | ProblemDetails]
    """

    kwargs = _get_kwargs(
        invoice_export_id=invoice_export_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeliverInvoiceExportRequest,
) -> InvoiceExport | ProblemDetails | None:
    """
    Args:
        invoice_export_id (str):
        body (DeliverInvoiceExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvoiceExport | ProblemDetails
    """

    return (
        await asyncio_detailed(
            invoice_export_id=invoice_export_id,
            client=client,
            body=body,
        )
    ).parsed
