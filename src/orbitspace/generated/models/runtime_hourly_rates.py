from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeHourlyRates")


@_attrs_define
class RuntimeHourlyRates:
    """Exact integer microunits per reserved resource-hour. Explicit zero is a free
    component; omission is rejected when publishing a free or metered schedule.

       Attributes:
           currency (str | Unset):
           cpu_microunits_per_vcpu_hour (str | Unset):
           memory_microunits_per_gib_hour (str | Unset):
           gpu_microunits_per_gpu_hour (str | Unset):
    """

    currency: str | Unset = UNSET
    cpu_microunits_per_vcpu_hour: str | Unset = UNSET
    memory_microunits_per_gib_hour: str | Unset = UNSET
    gpu_microunits_per_gpu_hour: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        cpu_microunits_per_vcpu_hour = self.cpu_microunits_per_vcpu_hour

        memory_microunits_per_gib_hour = self.memory_microunits_per_gib_hour

        gpu_microunits_per_gpu_hour = self.gpu_microunits_per_gpu_hour

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if cpu_microunits_per_vcpu_hour is not UNSET:
            field_dict["cpu_microunits_per_vcpu_hour"] = cpu_microunits_per_vcpu_hour
        if memory_microunits_per_gib_hour is not UNSET:
            field_dict["memory_microunits_per_gib_hour"] = (
                memory_microunits_per_gib_hour
            )
        if gpu_microunits_per_gpu_hour is not UNSET:
            field_dict["gpu_microunits_per_gpu_hour"] = gpu_microunits_per_gpu_hour

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        cpu_microunits_per_vcpu_hour = d.pop("cpu_microunits_per_vcpu_hour", UNSET)

        memory_microunits_per_gib_hour = d.pop("memory_microunits_per_gib_hour", UNSET)

        gpu_microunits_per_gpu_hour = d.pop("gpu_microunits_per_gpu_hour", UNSET)

        runtime_hourly_rates = cls(
            currency=currency,
            cpu_microunits_per_vcpu_hour=cpu_microunits_per_vcpu_hour,
            memory_microunits_per_gib_hour=memory_microunits_per_gib_hour,
            gpu_microunits_per_gpu_hour=gpu_microunits_per_gpu_hour,
        )

        runtime_hourly_rates.additional_properties = d
        return runtime_hourly_rates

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
