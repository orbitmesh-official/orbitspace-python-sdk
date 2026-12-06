from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_line_item import InvoiceLineItem
    from ..models.invoice_model_financials import InvoiceModelFinancials
    from ..models.invoice_runtime_financials import InvoiceRuntimeFinancials


T = TypeVar("T", bound="InvoiceExport")


@_attrs_define
class InvoiceExport:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        created_by (str | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        ledger_cutoff (datetime.datetime | Unset):
        provider (str | Unset):
        state (str | Unset):
        ledger_entry_count (str | Unset):
        ledger_manifest_digest (str | Unset):
        line_items (list[InvoiceLineItem] | Unset):
        delivery_attempts (int | Unset):
        available_at (datetime.datetime | Unset):
        provider_invoice_id (str | Unset):
        delivered_at (datetime.datetime | Unset):
        delivery_failed_at (datetime.datetime | Unset):
        last_error (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        model_financials (InvoiceModelFinancials | Unset):
        runtime_financials (InvoiceRuntimeFinancials | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    created_by: str | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    ledger_cutoff: datetime.datetime | Unset = UNSET
    provider: str | Unset = UNSET
    state: str | Unset = UNSET
    ledger_entry_count: str | Unset = UNSET
    ledger_manifest_digest: str | Unset = UNSET
    line_items: list[InvoiceLineItem] | Unset = UNSET
    delivery_attempts: int | Unset = UNSET
    available_at: datetime.datetime | Unset = UNSET
    provider_invoice_id: str | Unset = UNSET
    delivered_at: datetime.datetime | Unset = UNSET
    delivery_failed_at: datetime.datetime | Unset = UNSET
    last_error: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    model_financials: InvoiceModelFinancials | Unset = UNSET
    runtime_financials: InvoiceRuntimeFinancials | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        created_by = self.created_by

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        ledger_cutoff: str | Unset = UNSET
        if not isinstance(self.ledger_cutoff, Unset):
            ledger_cutoff = self.ledger_cutoff.isoformat()

        provider = self.provider

        state = self.state

        ledger_entry_count = self.ledger_entry_count

        ledger_manifest_digest = self.ledger_manifest_digest

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        delivery_attempts = self.delivery_attempts

        available_at: str | Unset = UNSET
        if not isinstance(self.available_at, Unset):
            available_at = self.available_at.isoformat()

        provider_invoice_id = self.provider_invoice_id

        delivered_at: str | Unset = UNSET
        if not isinstance(self.delivered_at, Unset):
            delivered_at = self.delivered_at.isoformat()

        delivery_failed_at: str | Unset = UNSET
        if not isinstance(self.delivery_failed_at, Unset):
            delivery_failed_at = self.delivery_failed_at.isoformat()

        last_error = self.last_error

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        model_financials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_financials, Unset):
            model_financials = self.model_financials.to_dict()

        runtime_financials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runtime_financials, Unset):
            runtime_financials = self.runtime_financials.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if ledger_cutoff is not UNSET:
            field_dict["ledger_cutoff"] = ledger_cutoff
        if provider is not UNSET:
            field_dict["provider"] = provider
        if state is not UNSET:
            field_dict["state"] = state
        if ledger_entry_count is not UNSET:
            field_dict["ledger_entry_count"] = ledger_entry_count
        if ledger_manifest_digest is not UNSET:
            field_dict["ledger_manifest_digest"] = ledger_manifest_digest
        if line_items is not UNSET:
            field_dict["line_items"] = line_items
        if delivery_attempts is not UNSET:
            field_dict["delivery_attempts"] = delivery_attempts
        if available_at is not UNSET:
            field_dict["available_at"] = available_at
        if provider_invoice_id is not UNSET:
            field_dict["provider_invoice_id"] = provider_invoice_id
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if delivery_failed_at is not UNSET:
            field_dict["delivery_failed_at"] = delivery_failed_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if model_financials is not UNSET:
            field_dict["model_financials"] = model_financials
        if runtime_financials is not UNSET:
            field_dict["runtime_financials"] = runtime_financials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_line_item import InvoiceLineItem
        from ..models.invoice_model_financials import InvoiceModelFinancials
        from ..models.invoice_runtime_financials import InvoiceRuntimeFinancials

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        created_by = d.pop("created_by", UNSET)

        _period_start = d.pop("period_start", UNSET)
        period_start: datetime.datetime | Unset
        if isinstance(_period_start, Unset):
            period_start = UNSET
        else:
            period_start = isoparse(_period_start)

        _period_end = d.pop("period_end", UNSET)
        period_end: datetime.datetime | Unset
        if isinstance(_period_end, Unset):
            period_end = UNSET
        else:
            period_end = isoparse(_period_end)

        _ledger_cutoff = d.pop("ledger_cutoff", UNSET)
        ledger_cutoff: datetime.datetime | Unset
        if isinstance(_ledger_cutoff, Unset):
            ledger_cutoff = UNSET
        else:
            ledger_cutoff = isoparse(_ledger_cutoff)

        provider = d.pop("provider", UNSET)

        state = d.pop("state", UNSET)

        ledger_entry_count = d.pop("ledger_entry_count", UNSET)

        ledger_manifest_digest = d.pop("ledger_manifest_digest", UNSET)

        _line_items = d.pop("line_items", UNSET)
        line_items: list[InvoiceLineItem] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = InvoiceLineItem.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        delivery_attempts = d.pop("delivery_attempts", UNSET)

        _available_at = d.pop("available_at", UNSET)
        available_at: datetime.datetime | Unset
        if isinstance(_available_at, Unset):
            available_at = UNSET
        else:
            available_at = isoparse(_available_at)

        provider_invoice_id = d.pop("provider_invoice_id", UNSET)

        _delivered_at = d.pop("delivered_at", UNSET)
        delivered_at: datetime.datetime | Unset
        if isinstance(_delivered_at, Unset):
            delivered_at = UNSET
        else:
            delivered_at = isoparse(_delivered_at)

        _delivery_failed_at = d.pop("delivery_failed_at", UNSET)
        delivery_failed_at: datetime.datetime | Unset
        if isinstance(_delivery_failed_at, Unset):
            delivery_failed_at = UNSET
        else:
            delivery_failed_at = isoparse(_delivery_failed_at)

        last_error = d.pop("last_error", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        _model_financials = d.pop("model_financials", UNSET)
        model_financials: InvoiceModelFinancials | Unset
        if isinstance(_model_financials, Unset):
            model_financials = UNSET
        else:
            model_financials = InvoiceModelFinancials.from_dict(_model_financials)

        _runtime_financials = d.pop("runtime_financials", UNSET)
        runtime_financials: InvoiceRuntimeFinancials | Unset
        if isinstance(_runtime_financials, Unset):
            runtime_financials = UNSET
        else:
            runtime_financials = InvoiceRuntimeFinancials.from_dict(_runtime_financials)

        invoice_export = cls(
            id=id,
            tenant_id=tenant_id,
            created_by=created_by,
            period_start=period_start,
            period_end=period_end,
            ledger_cutoff=ledger_cutoff,
            provider=provider,
            state=state,
            ledger_entry_count=ledger_entry_count,
            ledger_manifest_digest=ledger_manifest_digest,
            line_items=line_items,
            delivery_attempts=delivery_attempts,
            available_at=available_at,
            provider_invoice_id=provider_invoice_id,
            delivered_at=delivered_at,
            delivery_failed_at=delivery_failed_at,
            last_error=last_error,
            created_at=created_at,
            updated_at=updated_at,
            model_financials=model_financials,
            runtime_financials=runtime_financials,
        )

        invoice_export.additional_properties = d
        return invoice_export

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
