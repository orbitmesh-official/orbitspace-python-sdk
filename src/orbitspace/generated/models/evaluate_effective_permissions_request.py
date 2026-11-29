from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EvaluateEffectivePermissionsRequest")


@_attrs_define
class EvaluateEffectivePermissionsRequest:
    """
    Attributes:
        identity_id (str | Unset):
        scope_id (str | Unset):
        permission (str | Unset):
    """

    identity_id: str | Unset = UNSET
    scope_id: str | Unset = UNSET
    permission: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        scope_id = self.scope_id

        permission = self.permission

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if permission is not UNSET:
            field_dict["permission"] = permission

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        identity_id = d.pop("identity_id", UNSET)

        scope_id = d.pop("scope_id", UNSET)

        permission = d.pop("permission", UNSET)

        evaluate_effective_permissions_request = cls(
            identity_id=identity_id,
            scope_id=scope_id,
            permission=permission,
        )

        evaluate_effective_permissions_request.additional_properties = d
        return evaluate_effective_permissions_request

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
