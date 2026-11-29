from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TenantMembership")


@_attrs_define
class TenantMembership:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        identity_id (str | Unset):
        role (str | Unset):
        status (str | Unset):
        source (str | Unset):
        external_id (str | Unset):
        disabled_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        provider_id (str | Unset):
        external_username (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    identity_id: str | Unset = UNSET
    role: str | Unset = UNSET
    status: str | Unset = UNSET
    source: str | Unset = UNSET
    external_id: str | Unset = UNSET
    disabled_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    provider_id: str | Unset = UNSET
    external_username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        identity_id = self.identity_id

        role = self.role

        status = self.status

        source = self.source

        external_id = self.external_id

        disabled_at: str | Unset = UNSET
        if not isinstance(self.disabled_at, Unset):
            disabled_at = self.disabled_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        provider_id = self.provider_id

        external_username = self.external_username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if role is not UNSET:
            field_dict["role"] = role
        if status is not UNSET:
            field_dict["status"] = status
        if source is not UNSET:
            field_dict["source"] = source
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if disabled_at is not UNSET:
            field_dict["disabled_at"] = disabled_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if provider_id is not UNSET:
            field_dict["provider_id"] = provider_id
        if external_username is not UNSET:
            field_dict["external_username"] = external_username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        identity_id = d.pop("identity_id", UNSET)

        role = d.pop("role", UNSET)

        status = d.pop("status", UNSET)

        source = d.pop("source", UNSET)

        external_id = d.pop("external_id", UNSET)

        _disabled_at = d.pop("disabled_at", UNSET)
        disabled_at: datetime.datetime | Unset
        if isinstance(_disabled_at, Unset):
            disabled_at = UNSET
        else:
            disabled_at = isoparse(_disabled_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        provider_id = d.pop("provider_id", UNSET)

        external_username = d.pop("external_username", UNSET)

        tenant_membership = cls(
            id=id,
            tenant_id=tenant_id,
            identity_id=identity_id,
            role=role,
            status=status,
            source=source,
            external_id=external_id,
            disabled_at=disabled_at,
            created_at=created_at,
            updated_at=updated_at,
            provider_id=provider_id,
            external_username=external_username,
        )

        tenant_membership.additional_properties = d
        return tenant_membership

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
