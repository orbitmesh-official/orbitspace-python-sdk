from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.effective_permission_source import EffectivePermissionSource
    from ..models.policy_scope import PolicyScope


T = TypeVar("T", bound="EffectivePermissions")


@_attrs_define
class EffectivePermissions:
    """
    Attributes:
        identity_id (str | Unset):
        scope (PolicyScope | Unset):
        permissions (list[str] | Unset):
        sources (list[EffectivePermissionSource] | Unset):
        allowed (bool | Unset):
    """

    identity_id: str | Unset = UNSET
    scope: PolicyScope | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    sources: list[EffectivePermissionSource] | Unset = UNSET
    allowed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.to_dict()

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        allowed = self.allowed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if sources is not UNSET:
            field_dict["sources"] = sources
        if allowed is not UNSET:
            field_dict["allowed"] = allowed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.effective_permission_source import EffectivePermissionSource
        from ..models.policy_scope import PolicyScope

        d = dict(src_dict)
        identity_id = d.pop("identity_id", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: PolicyScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = PolicyScope.from_dict(_scope)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        _sources = d.pop("sources", UNSET)
        sources: list[EffectivePermissionSource] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = EffectivePermissionSource.from_dict(sources_item_data)

                sources.append(sources_item)

        allowed = d.pop("allowed", UNSET)

        effective_permissions = cls(
            identity_id=identity_id,
            scope=scope,
            permissions=permissions,
            sources=sources,
            allowed=allowed,
        )

        effective_permissions.additional_properties = d
        return effective_permissions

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
