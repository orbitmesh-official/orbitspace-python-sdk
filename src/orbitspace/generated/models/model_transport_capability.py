from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelTransportCapability")


@_attrs_define
class ModelTransportCapability:
    """
    Attributes:
        delivery_mode (str | Unset):
        supported (bool | Unset):
        usage_reported (bool | Unset):
        cache_usage_reported (bool | Unset):
        cache_read_reported (bool | Unset):
        cache_write_reported (bool | Unset):
        latency_ms (str | Unset):
        error_code (str | Unset):
        error_message (str | Unset):
    """

    delivery_mode: str | Unset = UNSET
    supported: bool | Unset = UNSET
    usage_reported: bool | Unset = UNSET
    cache_usage_reported: bool | Unset = UNSET
    cache_read_reported: bool | Unset = UNSET
    cache_write_reported: bool | Unset = UNSET
    latency_ms: str | Unset = UNSET
    error_code: str | Unset = UNSET
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery_mode = self.delivery_mode

        supported = self.supported

        usage_reported = self.usage_reported

        cache_usage_reported = self.cache_usage_reported

        cache_read_reported = self.cache_read_reported

        cache_write_reported = self.cache_write_reported

        latency_ms = self.latency_ms

        error_code = self.error_code

        error_message = self.error_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if delivery_mode is not UNSET:
            field_dict["delivery_mode"] = delivery_mode
        if supported is not UNSET:
            field_dict["supported"] = supported
        if usage_reported is not UNSET:
            field_dict["usage_reported"] = usage_reported
        if cache_usage_reported is not UNSET:
            field_dict["cache_usage_reported"] = cache_usage_reported
        if cache_read_reported is not UNSET:
            field_dict["cache_read_reported"] = cache_read_reported
        if cache_write_reported is not UNSET:
            field_dict["cache_write_reported"] = cache_write_reported
        if latency_ms is not UNSET:
            field_dict["latency_ms"] = latency_ms
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if error_message is not UNSET:
            field_dict["error_message"] = error_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_mode = d.pop("delivery_mode", UNSET)

        supported = d.pop("supported", UNSET)

        usage_reported = d.pop("usage_reported", UNSET)

        cache_usage_reported = d.pop("cache_usage_reported", UNSET)

        cache_read_reported = d.pop("cache_read_reported", UNSET)

        cache_write_reported = d.pop("cache_write_reported", UNSET)

        latency_ms = d.pop("latency_ms", UNSET)

        error_code = d.pop("error_code", UNSET)

        error_message = d.pop("error_message", UNSET)

        model_transport_capability = cls(
            delivery_mode=delivery_mode,
            supported=supported,
            usage_reported=usage_reported,
            cache_usage_reported=cache_usage_reported,
            cache_read_reported=cache_read_reported,
            cache_write_reported=cache_write_reported,
            latency_ms=latency_ms,
            error_code=error_code,
            error_message=error_message,
        )

        model_transport_capability.additional_properties = d
        return model_transport_capability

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
