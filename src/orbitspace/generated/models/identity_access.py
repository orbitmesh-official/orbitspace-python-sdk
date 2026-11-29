from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity import Identity
    from ..models.tenant_membership import TenantMembership


T = TypeVar("T", bound="IdentityAccess")


@_attrs_define
class IdentityAccess:
    """
    Attributes:
        identity (Identity | Unset):
        tenant_id (str | Unset):
        role (str | Unset):
        scopes (list[str] | Unset):
        membership (TenantMembership | Unset):
        permissions (list[str] | Unset):
    """

    identity: Identity | Unset = UNSET
    tenant_id: str | Unset = UNSET
    role: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    membership: TenantMembership | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.identity, Unset):
            identity = self.identity.to_dict()

        tenant_id = self.tenant_id

        role = self.role

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        membership: dict[str, Any] | Unset = UNSET
        if not isinstance(self.membership, Unset):
            membership = self.membership.to_dict()

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity is not UNSET:
            field_dict["identity"] = identity
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if role is not UNSET:
            field_dict["role"] = role
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if membership is not UNSET:
            field_dict["membership"] = membership
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identity import Identity
        from ..models.tenant_membership import TenantMembership

        d = dict(src_dict)
        _identity = d.pop("identity", UNSET)
        identity: Identity | Unset
        if isinstance(_identity, Unset):
            identity = UNSET
        else:
            identity = Identity.from_dict(_identity)

        tenant_id = d.pop("tenant_id", UNSET)

        role = d.pop("role", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        _membership = d.pop("membership", UNSET)
        membership: TenantMembership | Unset
        if isinstance(_membership, Unset):
            membership = UNSET
        else:
            membership = TenantMembership.from_dict(_membership)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        identity_access = cls(
            identity=identity,
            tenant_id=tenant_id,
            role=role,
            scopes=scopes,
            membership=membership,
            permissions=permissions,
        )

        identity_access.additional_properties = d
        return identity_access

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
