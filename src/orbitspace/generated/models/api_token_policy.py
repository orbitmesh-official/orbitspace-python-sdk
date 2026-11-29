from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="APITokenPolicy")


@_attrs_define
class APITokenPolicy:
    """
    Attributes:
        default_ttl (str | Unset):
        max_ttl (str | Unset):
        allow_no_expiration (bool | Unset):
        current_client_ip (str | Unset):
    """

    default_ttl: str | Unset = UNSET
    max_ttl: str | Unset = UNSET
    allow_no_expiration: bool | Unset = UNSET
    current_client_ip: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_ttl = self.default_ttl

        max_ttl = self.max_ttl

        allow_no_expiration = self.allow_no_expiration

        current_client_ip = self.current_client_ip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_ttl is not UNSET:
            field_dict["default_ttl"] = default_ttl
        if max_ttl is not UNSET:
            field_dict["max_ttl"] = max_ttl
        if allow_no_expiration is not UNSET:
            field_dict["allow_no_expiration"] = allow_no_expiration
        if current_client_ip is not UNSET:
            field_dict["current_client_ip"] = current_client_ip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        default_ttl = d.pop("default_ttl", UNSET)

        max_ttl = d.pop("max_ttl", UNSET)

        allow_no_expiration = d.pop("allow_no_expiration", UNSET)

        current_client_ip = d.pop("current_client_ip", UNSET)

        api_token_policy = cls(
            default_ttl=default_ttl,
            max_ttl=max_ttl,
            allow_no_expiration=allow_no_expiration,
            current_client_ip=current_client_ip,
        )

        api_token_policy.additional_properties = d
        return api_token_policy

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
