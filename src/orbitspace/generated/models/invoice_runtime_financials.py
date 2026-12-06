from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_financial_total import RuntimeFinancialTotal


T = TypeVar("T", bound="InvoiceRuntimeFinancials")


@_attrs_define
class InvoiceRuntimeFinancials:
    """
    Attributes:
        schema_version (str | Unset):
        totals (list[RuntimeFinancialTotal] | Unset):
        entry_ids (list[str] | Unset):
        ledger_manifest_digest (str | Unset):
        complete (bool | Unset):
        unsettled_segments (str | Unset):
    """

    schema_version: str | Unset = UNSET
    totals: list[RuntimeFinancialTotal] | Unset = UNSET
    entry_ids: list[str] | Unset = UNSET
    ledger_manifest_digest: str | Unset = UNSET
    complete: bool | Unset = UNSET
    unsettled_segments: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        totals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = []
            for totals_item_data in self.totals:
                totals_item = totals_item_data.to_dict()
                totals.append(totals_item)

        entry_ids: list[str] | Unset = UNSET
        if not isinstance(self.entry_ids, Unset):
            entry_ids = self.entry_ids

        ledger_manifest_digest = self.ledger_manifest_digest

        complete = self.complete

        unsettled_segments = self.unsettled_segments

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if totals is not UNSET:
            field_dict["totals"] = totals
        if entry_ids is not UNSET:
            field_dict["entry_ids"] = entry_ids
        if ledger_manifest_digest is not UNSET:
            field_dict["ledger_manifest_digest"] = ledger_manifest_digest
        if complete is not UNSET:
            field_dict["complete"] = complete
        if unsettled_segments is not UNSET:
            field_dict["unsettled_segments"] = unsettled_segments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_financial_total import RuntimeFinancialTotal

        d = dict(src_dict)
        schema_version = d.pop("schema_version", UNSET)

        _totals = d.pop("totals", UNSET)
        totals: list[RuntimeFinancialTotal] | Unset = UNSET
        if _totals is not UNSET:
            totals = []
            for totals_item_data in _totals:
                totals_item = RuntimeFinancialTotal.from_dict(totals_item_data)

                totals.append(totals_item)

        entry_ids = cast(list[str], d.pop("entry_ids", UNSET))

        ledger_manifest_digest = d.pop("ledger_manifest_digest", UNSET)

        complete = d.pop("complete", UNSET)

        unsettled_segments = d.pop("unsettled_segments", UNSET)

        invoice_runtime_financials = cls(
            schema_version=schema_version,
            totals=totals,
            entry_ids=entry_ids,
            ledger_manifest_digest=ledger_manifest_digest,
            complete=complete,
            unsettled_segments=unsettled_segments,
        )

        invoice_runtime_financials.additional_properties = d
        return invoice_runtime_financials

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
