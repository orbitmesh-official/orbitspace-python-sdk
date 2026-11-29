from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateEdgeResourceHandleRequest")


@_attrs_define
class CreateEdgeResourceHandleRequest:
    """
    Attributes:
        policy_scope_id (str | Unset):
        host_id (str | Unset):
        opaque_resource_key (str | Unset):
        digest_sha256 (str | Unset):
        content_type (str | Unset):
        size_bytes (str | Unset):
        allowed_operations (list[str] | Unset):
        expires_at (datetime.datetime | Unset):
    """

    policy_scope_id: str | Unset = UNSET
    host_id: str | Unset = UNSET
    opaque_resource_key: str | Unset = UNSET
    digest_sha256: str | Unset = UNSET
    content_type: str | Unset = UNSET
    size_bytes: str | Unset = UNSET
    allowed_operations: list[str] | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_scope_id = self.policy_scope_id

        host_id = self.host_id

        opaque_resource_key = self.opaque_resource_key

        digest_sha256 = self.digest_sha256

        content_type = self.content_type

        size_bytes = self.size_bytes

        allowed_operations: list[str] | Unset = UNSET
        if not isinstance(self.allowed_operations, Unset):
            allowed_operations = self.allowed_operations

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if host_id is not UNSET:
            field_dict["host_id"] = host_id
        if opaque_resource_key is not UNSET:
            field_dict["opaque_resource_key"] = opaque_resource_key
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_scope_id = d.pop("policy_scope_id", UNSET)

        host_id = d.pop("host_id", UNSET)

        opaque_resource_key = d.pop("opaque_resource_key", UNSET)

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

        create_edge_resource_handle_request = cls(
            policy_scope_id=policy_scope_id,
            host_id=host_id,
            opaque_resource_key=opaque_resource_key,
            digest_sha256=digest_sha256,
            content_type=content_type,
            size_bytes=size_bytes,
            allowed_operations=allowed_operations,
            expires_at=expires_at,
        )

        create_edge_resource_handle_request.additional_properties = d
        return create_edge_resource_handle_request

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
