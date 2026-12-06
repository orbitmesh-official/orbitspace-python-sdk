from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_financial_currency_total import ModelFinancialCurrencyTotal


T = TypeVar("T", bound="InvoiceModelFinancials")


@_attrs_define
class InvoiceModelFinancials:
    """
    Attributes:
        schema_version (str | Unset):
        ledger_entry_count (str | Unset):
        ledger_manifest_digest (str | Unset):
        totals (list[ModelFinancialCurrencyTotal] | Unset):
        legacy_usage_entry_count (str | Unset):
        complete (bool | Unset):
        external_usage_entry_count (str | Unset):
    """

    schema_version: str | Unset = UNSET
    ledger_entry_count: str | Unset = UNSET
    ledger_manifest_digest: str | Unset = UNSET
    totals: list[ModelFinancialCurrencyTotal] | Unset = UNSET
    legacy_usage_entry_count: str | Unset = UNSET
    complete: bool | Unset = UNSET
    external_usage_entry_count: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        ledger_entry_count = self.ledger_entry_count

        ledger_manifest_digest = self.ledger_manifest_digest

        totals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = []
            for totals_item_data in self.totals:
                totals_item = totals_item_data.to_dict()
                totals.append(totals_item)

        legacy_usage_entry_count = self.legacy_usage_entry_count

        complete = self.complete

        external_usage_entry_count = self.external_usage_entry_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if ledger_entry_count is not UNSET:
            field_dict["ledger_entry_count"] = ledger_entry_count
        if ledger_manifest_digest is not UNSET:
            field_dict["ledger_manifest_digest"] = ledger_manifest_digest
        if totals is not UNSET:
            field_dict["totals"] = totals
        if legacy_usage_entry_count is not UNSET:
            field_dict["legacy_usage_entry_count"] = legacy_usage_entry_count
        if complete is not UNSET:
            field_dict["complete"] = complete
        if external_usage_entry_count is not UNSET:
            field_dict["external_usage_entry_count"] = external_usage_entry_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_financial_currency_total import ModelFinancialCurrencyTotal

        d = dict(src_dict)
        schema_version = d.pop("schema_version", UNSET)

        ledger_entry_count = d.pop("ledger_entry_count", UNSET)

        ledger_manifest_digest = d.pop("ledger_manifest_digest", UNSET)

        _totals = d.pop("totals", UNSET)
        totals: list[ModelFinancialCurrencyTotal] | Unset = UNSET
        if _totals is not UNSET:
            totals = []
            for totals_item_data in _totals:
                totals_item = ModelFinancialCurrencyTotal.from_dict(totals_item_data)

                totals.append(totals_item)

        legacy_usage_entry_count = d.pop("legacy_usage_entry_count", UNSET)

        complete = d.pop("complete", UNSET)

        external_usage_entry_count = d.pop("external_usage_entry_count", UNSET)

        invoice_model_financials = cls(
            schema_version=schema_version,
            ledger_entry_count=ledger_entry_count,
            ledger_manifest_digest=ledger_manifest_digest,
            totals=totals,
            legacy_usage_entry_count=legacy_usage_entry_count,
            complete=complete,
            external_usage_entry_count=external_usage_entry_count,
        )

        invoice_model_financials.additional_properties = d
        return invoice_model_financials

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
