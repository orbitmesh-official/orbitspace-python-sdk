from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_ledger_entry import UsageLedgerEntry


T = TypeVar("T", bound="InvoiceExportEntry")


@_attrs_define
class InvoiceExportEntry:
    """
    Attributes:
        id (str | Unset):
        invoice_export_id (str | Unset):
        ledger_entry (UsageLedgerEntry | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    invoice_export_id: str | Unset = UNSET
    ledger_entry: UsageLedgerEntry | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        invoice_export_id = self.invoice_export_id

        ledger_entry: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ledger_entry, Unset):
            ledger_entry = self.ledger_entry.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if invoice_export_id is not UNSET:
            field_dict["invoice_export_id"] = invoice_export_id
        if ledger_entry is not UNSET:
            field_dict["ledger_entry"] = ledger_entry
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_ledger_entry import UsageLedgerEntry

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        invoice_export_id = d.pop("invoice_export_id", UNSET)

        _ledger_entry = d.pop("ledger_entry", UNSET)
        ledger_entry: UsageLedgerEntry | Unset
        if isinstance(_ledger_entry, Unset):
            ledger_entry = UNSET
        else:
            ledger_entry = UsageLedgerEntry.from_dict(_ledger_entry)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        invoice_export_entry = cls(
            id=id,
            invoice_export_id=invoice_export_id,
            ledger_entry=ledger_entry,
            created_at=created_at,
        )

        invoice_export_entry.additional_properties = d
        return invoice_export_entry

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
