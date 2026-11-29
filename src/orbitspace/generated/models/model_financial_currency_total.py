from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelFinancialCurrencyTotal")


@_attrs_define
class ModelFinancialCurrencyTotal:
    """
    Attributes:
        purpose (str | Unset):
        currency (str | Unset):
        posted_microunits (str | Unset): Exact signed decimal integer, with no int64 aggregate or floating-point
             limit. This is the journal sum, not an estimate of unsettled money due.
        entry_count (str | Unset):
        run_count (str | Unset):
        priced_runs (str | Unset):
        free_runs (str | Unset):
        unpriced_runs (str | Unset):
        incomplete_runs (str | Unset):
    """

    purpose: str | Unset = UNSET
    currency: str | Unset = UNSET
    posted_microunits: str | Unset = UNSET
    entry_count: str | Unset = UNSET
    run_count: str | Unset = UNSET
    priced_runs: str | Unset = UNSET
    free_runs: str | Unset = UNSET
    unpriced_runs: str | Unset = UNSET
    incomplete_runs: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        purpose = self.purpose

        currency = self.currency

        posted_microunits = self.posted_microunits

        entry_count = self.entry_count

        run_count = self.run_count

        priced_runs = self.priced_runs

        free_runs = self.free_runs

        unpriced_runs = self.unpriced_runs

        incomplete_runs = self.incomplete_runs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if currency is not UNSET:
            field_dict["currency"] = currency
        if posted_microunits is not UNSET:
            field_dict["posted_microunits"] = posted_microunits
        if entry_count is not UNSET:
            field_dict["entry_count"] = entry_count
        if run_count is not UNSET:
            field_dict["run_count"] = run_count
        if priced_runs is not UNSET:
            field_dict["priced_runs"] = priced_runs
        if free_runs is not UNSET:
            field_dict["free_runs"] = free_runs
        if unpriced_runs is not UNSET:
            field_dict["unpriced_runs"] = unpriced_runs
        if incomplete_runs is not UNSET:
            field_dict["incomplete_runs"] = incomplete_runs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        purpose = d.pop("purpose", UNSET)

        currency = d.pop("currency", UNSET)

        posted_microunits = d.pop("posted_microunits", UNSET)

        entry_count = d.pop("entry_count", UNSET)

        run_count = d.pop("run_count", UNSET)

        priced_runs = d.pop("priced_runs", UNSET)

        free_runs = d.pop("free_runs", UNSET)

        unpriced_runs = d.pop("unpriced_runs", UNSET)

        incomplete_runs = d.pop("incomplete_runs", UNSET)

        model_financial_currency_total = cls(
            purpose=purpose,
            currency=currency,
            posted_microunits=posted_microunits,
            entry_count=entry_count,
            run_count=run_count,
            priced_runs=priced_runs,
            free_runs=free_runs,
            unpriced_runs=unpriced_runs,
            incomplete_runs=incomplete_runs,
        )

        model_financial_currency_total.additional_properties = d
        return model_financial_currency_total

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
