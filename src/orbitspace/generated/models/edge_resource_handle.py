from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="EdgeResourceHandle")


@_attrs_define
class EdgeResourceHandle:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        policy_scope_id (str | Unset):
        host_id (str | Unset):
        digest_sha256 (str | Unset):
        content_type (str | Unset):
        size_bytes (str | Unset):
        allowed_operations (list[str] | Unset):
        expires_at (datetime.datetime | Unset):
        status (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    host_id: str | Unset = UNSET
    digest_sha256: str | Unset = UNSET
    content_type: str | Unset = UNSET
    size_bytes: str | Unset = UNSET
    allowed_operations: list[str] | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    status: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        policy_scope_id = self.policy_scope_id

        host_id = self.host_id

        digest_sha256 = self.digest_sha256

        content_type = self.content_type

        size_bytes = self.size_bytes

        allowed_operations: list[str] | Unset = UNSET
        if not isinstance(self.allowed_operations, Unset):
            allowed_operations = self.allowed_operations

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        status = self.status

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if host_id is not UNSET:
            field_dict["host_id"] = host_id
        if digest_sha256 is not UNSET:
            field_dict["digest_sha256"] = digest_sha256
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if allowed_operations is not UNSET:
            field_dict["allowed_operations"] = allowed_operations
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if status is not UNSET:
            field_dict["status"] = status
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        host_id = d.pop("host_id", UNSET)

        digest_sha256 = d.pop("digest_sha256", UNSET)

        content_type = d.pop("content_type", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        allowed_operations = cast(list[str], d.pop("allowed_operations", UNSET))

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        status = d.pop("status", UNSET)

        created_by = d.pop("created_by", UNSET)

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

        edge_resource_handle = cls(
            id=id,
            tenant_id=tenant_id,
            policy_scope_id=policy_scope_id,
            host_id=host_id,
            digest_sha256=digest_sha256,
            content_type=content_type,
            size_bytes=size_bytes,
            allowed_operations=allowed_operations,
            expires_at=expires_at,
            status=status,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        edge_resource_handle.additional_properties = d
        return edge_resource_handle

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
