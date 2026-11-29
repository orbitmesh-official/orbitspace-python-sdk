from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpsertIdentityProviderGroupMappingRequest")


@_attrs_define
class UpsertIdentityProviderGroupMappingRequest:
    """
    Attributes:
        provider_id (str | Unset):
        external_group (str | Unset):
        role (str | Unset):
    """

    provider_id: str | Unset = UNSET
    external_group: str | Unset = UNSET
    role: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_id = self.provider_id

        external_group = self.external_group

        role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if provider_id is not UNSET:
            field_dict["provider_id"] = provider_id
        if external_group is not UNSET:
            field_dict["external_group"] = external_group
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider_id = d.pop("provider_id", UNSET)

        external_group = d.pop("external_group", UNSET)

        role = d.pop("role", UNSET)

        upsert_identity_provider_group_mapping_request = cls(
            provider_id=provider_id,
            external_group=external_group,
            role=role,
        )

        upsert_identity_provider_group_mapping_request.additional_properties = d
        return upsert_identity_provider_group_mapping_request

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
