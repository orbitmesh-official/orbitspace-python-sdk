from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IPAccessPolicy")


@_attrs_define
class IPAccessPolicy:
    """Optional source restriction for machine clients; empty is unrestricted.

    Attributes:
        allowed_ip_ranges (list[str] | Unset):
    """

    allowed_ip_ranges: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_ip_ranges: list[str] | Unset = UNSET
        if not isinstance(self.allowed_ip_ranges, Unset):
            allowed_ip_ranges = self.allowed_ip_ranges

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_ip_ranges is not UNSET:
            field_dict["allowed_ip_ranges"] = allowed_ip_ranges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed_ip_ranges = cast(list[str], d.pop("allowed_ip_ranges", UNSET))

        ip_access_policy = cls(
            allowed_ip_ranges=allowed_ip_ranges,
        )

        ip_access_policy.additional_properties = d
        return ip_access_policy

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
