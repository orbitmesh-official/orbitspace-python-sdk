from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateRegistryResourceRequest")


@_attrs_define
class CreateRegistryResourceRequest:
    """
    Attributes:
        kind (str | Unset):
        name (str | Unset):
        description (str | Unset):
        scope (str | Unset):
        policy_scope_id (str | Unset):
    """

    kind: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    scope: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        name = self.name

        description = self.description

        scope = self.scope

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if scope is not UNSET:
            field_dict["scope"] = scope
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        scope = d.pop("scope", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        create_registry_resource_request = cls(
            kind=kind,
            name=name,
            description=description,
            scope=scope,
            policy_scope_id=policy_scope_id,
        )

        create_registry_resource_request.additional_properties = d
        return create_registry_resource_request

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
