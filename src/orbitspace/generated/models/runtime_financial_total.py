from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeFinancialTotal")


@_attrs_define
class RuntimeFinancialTotal:
    """
    Attributes:
        currency (str | Unset):
        posted_microunits (str | Unset):
        estimated_microunits (str | Unset):
        segment_count (str | Unset):
        priced_segments (str | Unset):
        free_segments (str | Unset):
        included_segments (str | Unset):
        active_segments (str | Unset):
        unknown_segments (str | Unset):
    """

    currency: str | Unset = UNSET
    posted_microunits: str | Unset = UNSET
    estimated_microunits: str | Unset = UNSET
    segment_count: str | Unset = UNSET
    priced_segments: str | Unset = UNSET
    free_segments: str | Unset = UNSET
    included_segments: str | Unset = UNSET
    active_segments: str | Unset = UNSET
    unknown_segments: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        posted_microunits = self.posted_microunits

        estimated_microunits = self.estimated_microunits

        segment_count = self.segment_count

        priced_segments = self.priced_segments

        free_segments = self.free_segments

        included_segments = self.included_segments

        active_segments = self.active_segments

        unknown_segments = self.unknown_segments

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if posted_microunits is not UNSET:
            field_dict["posted_microunits"] = posted_microunits
        if estimated_microunits is not UNSET:
            field_dict["estimated_microunits"] = estimated_microunits
        if segment_count is not UNSET:
            field_dict["segment_count"] = segment_count
        if priced_segments is not UNSET:
            field_dict["priced_segments"] = priced_segments
        if free_segments is not UNSET:
            field_dict["free_segments"] = free_segments
        if included_segments is not UNSET:
            field_dict["included_segments"] = included_segments
        if active_segments is not UNSET:
            field_dict["active_segments"] = active_segments
        if unknown_segments is not UNSET:
            field_dict["unknown_segments"] = unknown_segments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        posted_microunits = d.pop("posted_microunits", UNSET)

        estimated_microunits = d.pop("estimated_microunits", UNSET)

        segment_count = d.pop("segment_count", UNSET)

        priced_segments = d.pop("priced_segments", UNSET)

        free_segments = d.pop("free_segments", UNSET)

        included_segments = d.pop("included_segments", UNSET)

        active_segments = d.pop("active_segments", UNSET)

        unknown_segments = d.pop("unknown_segments", UNSET)

        runtime_financial_total = cls(
            currency=currency,
            posted_microunits=posted_microunits,
            estimated_microunits=estimated_microunits,
            segment_count=segment_count,
            priced_segments=priced_segments,
            free_segments=free_segments,
            included_segments=included_segments,
            active_segments=active_segments,
            unknown_segments=unknown_segments,
        )

        runtime_financial_total.additional_properties = d
        return runtime_financial_total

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
