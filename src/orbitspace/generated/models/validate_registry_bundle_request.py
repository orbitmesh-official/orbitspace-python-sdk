from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ValidateRegistryBundleRequest")


@_attrs_define
class ValidateRegistryBundleRequest:
    """
    Attributes:
        bundle_json (str | Unset): Original JSON is retained as text so signature normalization never loses
             integer precision through google.protobuf.Struct's double representation.
        policy_scope_id (str | Unset): Optional destination project for a tenant bundle. Global imports reject it.
    """

    bundle_json: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bundle_json = self.bundle_json

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bundle_json is not UNSET:
            field_dict["bundle_json"] = bundle_json
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bundle_json = d.pop("bundle_json", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        validate_registry_bundle_request = cls(
            bundle_json=bundle_json,
            policy_scope_id=policy_scope_id,
        )

        validate_registry_bundle_request.additional_properties = d
        return validate_registry_bundle_request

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
