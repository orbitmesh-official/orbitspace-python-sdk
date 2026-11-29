from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EffectivePermissionSource")


@_attrs_define
class EffectivePermissionSource:
    """
    Attributes:
        kind (str | Unset):
        binding_id (str | Unset):
        scope_id (str | Unset):
        subject_id (str | Unset):
        role_id (str | Unset):
        role_slug (str | Unset):
        permissions (list[str] | Unset):
    """

    kind: str | Unset = UNSET
    binding_id: str | Unset = UNSET
    scope_id: str | Unset = UNSET
    subject_id: str | Unset = UNSET
    role_id: str | Unset = UNSET
    role_slug: str | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        binding_id = self.binding_id

        scope_id = self.scope_id

        subject_id = self.subject_id

        role_id = self.role_id

        role_slug = self.role_slug

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if binding_id is not UNSET:
            field_dict["binding_id"] = binding_id
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if subject_id is not UNSET:
            field_dict["subject_id"] = subject_id
        if role_id is not UNSET:
            field_dict["role_id"] = role_id
        if role_slug is not UNSET:
            field_dict["role_slug"] = role_slug
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind", UNSET)

        binding_id = d.pop("binding_id", UNSET)

        scope_id = d.pop("scope_id", UNSET)

        subject_id = d.pop("subject_id", UNSET)

        role_id = d.pop("role_id", UNSET)

        role_slug = d.pop("role_slug", UNSET)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        effective_permission_source = cls(
            kind=kind,
            binding_id=binding_id,
            scope_id=scope_id,
            subject_id=subject_id,
            role_id=role_id,
            role_slug=role_slug,
            permissions=permissions,
        )

        effective_permission_source.additional_properties = d
        return effective_permission_source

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
