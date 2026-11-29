from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationQuotaPolicy")


@_attrs_define
class ApplicationQuotaPolicy:
    """UTC calendar-month limits. Zero inherits the tenant limit without adding
    an application limit. Every Agent Run, including delegates and retries,
    belongs to the initiating application. Cache tokens remain input tokens.

       Attributes:
           monthly_runs (str | Unset):
           max_active_runs (int | Unset):
           total_tokens (str | Unset):
           model_cost_microunits (str | Unset):
           compute_ms (str | Unset):
           gpu_ms (str | Unset):
           currency (str | Unset):
    """

    monthly_runs: str | Unset = UNSET
    max_active_runs: int | Unset = UNSET
    total_tokens: str | Unset = UNSET
    model_cost_microunits: str | Unset = UNSET
    compute_ms: str | Unset = UNSET
    gpu_ms: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        monthly_runs = self.monthly_runs

        max_active_runs = self.max_active_runs

        total_tokens = self.total_tokens

        model_cost_microunits = self.model_cost_microunits

        compute_ms = self.compute_ms

        gpu_ms = self.gpu_ms

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if monthly_runs is not UNSET:
            field_dict["monthly_runs"] = monthly_runs
        if max_active_runs is not UNSET:
            field_dict["max_active_runs"] = max_active_runs
        if total_tokens is not UNSET:
            field_dict["total_tokens"] = total_tokens
        if model_cost_microunits is not UNSET:
            field_dict["model_cost_microunits"] = model_cost_microunits
        if compute_ms is not UNSET:
            field_dict["compute_ms"] = compute_ms
        if gpu_ms is not UNSET:
            field_dict["gpu_ms"] = gpu_ms
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        monthly_runs = d.pop("monthly_runs", UNSET)

        max_active_runs = d.pop("max_active_runs", UNSET)

        total_tokens = d.pop("total_tokens", UNSET)

        model_cost_microunits = d.pop("model_cost_microunits", UNSET)

        compute_ms = d.pop("compute_ms", UNSET)

        gpu_ms = d.pop("gpu_ms", UNSET)

        currency = d.pop("currency", UNSET)

        application_quota_policy = cls(
            monthly_runs=monthly_runs,
            max_active_runs=max_active_runs,
            total_tokens=total_tokens,
            model_cost_microunits=model_cost_microunits,
            compute_ms=compute_ms,
            gpu_ms=gpu_ms,
            currency=currency,
        )

        application_quota_policy.additional_properties = d
        return application_quota_policy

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
