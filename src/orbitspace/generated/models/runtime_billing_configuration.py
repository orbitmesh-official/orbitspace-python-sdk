from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_hourly_rates import RuntimeHourlyRates


T = TypeVar("T", bound="RuntimeBillingConfiguration")


@_attrs_define
class RuntimeBillingConfiguration:
    """
    Attributes:
        mode (str | Unset): external, included, free, metered. Workers permit external/included only.
        rates (RuntimeHourlyRates | Unset): Exact integer microunits per reserved resource-hour. Explicit zero is a free
             component; omission is rejected when publishing a free or metered schedule.
        rounding (str | Unset): Frozen settlement rule; metered/free prices use ceil_interval_microunits.
    """

    mode: str | Unset = UNSET
    rates: RuntimeHourlyRates | Unset = UNSET
    rounding: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        rounding = self.rounding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if rates is not UNSET:
            field_dict["rates"] = rates
        if rounding is not UNSET:
            field_dict["rounding"] = rounding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_hourly_rates import RuntimeHourlyRates

        d = dict(src_dict)
        mode = d.pop("mode", UNSET)

        _rates = d.pop("rates", UNSET)
        rates: RuntimeHourlyRates | Unset
        if isinstance(_rates, Unset):
            rates = UNSET
        else:
            rates = RuntimeHourlyRates.from_dict(_rates)

        rounding = d.pop("rounding", UNSET)

        runtime_billing_configuration = cls(
            mode=mode,
            rates=rates,
            rounding=rounding,
        )

        runtime_billing_configuration.additional_properties = d
        return runtime_billing_configuration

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
