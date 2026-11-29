from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InspectMCPOAuthRequest")


@_attrs_define
class InspectMCPOAuthRequest:
    """
    Attributes:
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        issuer (str | Unset):
    """

    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    issuer: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        issuer = self.issuer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if issuer is not UNSET:
            field_dict["issuer"] = issuer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        issuer = d.pop("issuer", UNSET)

        inspect_mcpo_auth_request = cls(
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            issuer=issuer,
        )

        inspect_mcpo_auth_request.additional_properties = d
        return inspect_mcpo_auth_request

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
