from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelAllocationBudget")


@_attrs_define
class ModelAllocationBudget:
    """
    Attributes:
        max_input_tokens (str | Unset):
        max_output_tokens (str | Unset):
        max_total_tokens (str | Unset):
        max_cost_microunits (str | Unset):
        max_compute_ms (str | Unset):
        max_gpu_ms (str | Unset):
    """

    max_input_tokens: str | Unset = UNSET
    max_output_tokens: str | Unset = UNSET
    max_total_tokens: str | Unset = UNSET
    max_cost_microunits: str | Unset = UNSET
    max_compute_ms: str | Unset = UNSET
    max_gpu_ms: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_input_tokens = self.max_input_tokens

        max_output_tokens = self.max_output_tokens

        max_total_tokens = self.max_total_tokens

        max_cost_microunits = self.max_cost_microunits

        max_compute_ms = self.max_compute_ms

        max_gpu_ms = self.max_gpu_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_input_tokens is not UNSET:
            field_dict["max_input_tokens"] = max_input_tokens
        if max_output_tokens is not UNSET:
            field_dict["max_output_tokens"] = max_output_tokens
        if max_total_tokens is not UNSET:
            field_dict["max_total_tokens"] = max_total_tokens
        if max_cost_microunits is not UNSET:
            field_dict["max_cost_microunits"] = max_cost_microunits
        if max_compute_ms is not UNSET:
            field_dict["max_compute_ms"] = max_compute_ms
        if max_gpu_ms is not UNSET:
            field_dict["max_gpu_ms"] = max_gpu_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_input_tokens = d.pop("max_input_tokens", UNSET)

        max_output_tokens = d.pop("max_output_tokens", UNSET)

        max_total_tokens = d.pop("max_total_tokens", UNSET)

        max_cost_microunits = d.pop("max_cost_microunits", UNSET)

        max_compute_ms = d.pop("max_compute_ms", UNSET)

        max_gpu_ms = d.pop("max_gpu_ms", UNSET)

        model_allocation_budget = cls(
            max_input_tokens=max_input_tokens,
            max_output_tokens=max_output_tokens,
            max_total_tokens=max_total_tokens,
            max_cost_microunits=max_cost_microunits,
            max_compute_ms=max_compute_ms,
            max_gpu_ms=max_gpu_ms,
        )

        model_allocation_budget.additional_properties = d
        return model_allocation_budget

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
