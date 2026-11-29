from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_export_entry import InvoiceExportEntry


T = TypeVar("T", bound="ListInvoiceExportEntriesResponse")


@_attrs_define
class ListInvoiceExportEntriesResponse:
    """
    Attributes:
        entries (list[InvoiceExportEntry] | Unset):
        next_page_token (str | Unset):
    """

    entries: list[InvoiceExportEntry] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item = entries_item_data.to_dict()
                entries.append(entries_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entries is not UNSET:
            field_dict["entries"] = entries
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_export_entry import InvoiceExportEntry

        d = dict(src_dict)
        _entries = d.pop("entries", UNSET)
        entries: list[InvoiceExportEntry] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:
                entries_item = InvoiceExportEntry.from_dict(entries_item_data)

                entries.append(entries_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_invoice_export_entries_response = cls(
            entries=entries,
            next_page_token=next_page_token,
        )

        list_invoice_export_entries_response.additional_properties = d
        return list_invoice_export_entries_response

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
