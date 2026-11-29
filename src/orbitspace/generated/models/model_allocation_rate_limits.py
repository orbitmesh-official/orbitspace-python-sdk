from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelAllocationRateLimits")


@_attrs_define
class ModelAllocationRateLimits:
    """
    Attributes:
        requests_per_minute (str | Unset):
        input_tokens_per_minute (str | Unset):
        output_tokens_per_minute (str | Unset):
        max_concurrency (str | Unset):
    """

    requests_per_minute: str | Unset = UNSET
    input_tokens_per_minute: str | Unset = UNSET
    output_tokens_per_minute: str | Unset = UNSET
    max_concurrency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        requests_per_minute = self.requests_per_minute

        input_tokens_per_minute = self.input_tokens_per_minute

        output_tokens_per_minute = self.output_tokens_per_minute

        max_concurrency = self.max_concurrency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if requests_per_minute is not UNSET:
            field_dict["requests_per_minute"] = requests_per_minute
        if input_tokens_per_minute is not UNSET:
            field_dict["input_tokens_per_minute"] = input_tokens_per_minute
        if output_tokens_per_minute is not UNSET:
            field_dict["output_tokens_per_minute"] = output_tokens_per_minute
        if max_concurrency is not UNSET:
            field_dict["max_concurrency"] = max_concurrency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requests_per_minute = d.pop("requests_per_minute", UNSET)

        input_tokens_per_minute = d.pop("input_tokens_per_minute", UNSET)

        output_tokens_per_minute = d.pop("output_tokens_per_minute", UNSET)

        max_concurrency = d.pop("max_concurrency", UNSET)

        model_allocation_rate_limits = cls(
            requests_per_minute=requests_per_minute,
            input_tokens_per_minute=input_tokens_per_minute,
            output_tokens_per_minute=output_tokens_per_minute,
            max_concurrency=max_concurrency,
        )

        model_allocation_rate_limits.additional_properties = d
        return model_allocation_rate_limits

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
