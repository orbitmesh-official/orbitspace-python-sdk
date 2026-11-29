from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Artifact")


@_attrs_define
class Artifact:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        tool_call_id (str | Unset):
        kind (str | Unset):
        name (str | Unset):
        content_type (str | Unset):
        checksum_sha256 (str | Unset):
        size_bytes (str | Unset):
        status (str | Unset):
        retention_until (datetime.datetime | Unset):
        ready_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        policy_scope_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    tool_call_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    name: str | Unset = UNSET
    content_type: str | Unset = UNSET
    checksum_sha256: str | Unset = UNSET
    size_bytes: str | Unset = UNSET
    status: str | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET
    ready_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        task_id = self.task_id

        run_id = self.run_id

        tool_call_id = self.tool_call_id

        kind = self.kind

        name = self.name

        content_type = self.content_type

        checksum_sha256 = self.checksum_sha256

        size_bytes = self.size_bytes

        status = self.status

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        ready_at: str | Unset = UNSET
        if not isinstance(self.ready_at, Unset):
            ready_at = self.ready_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if tool_call_id is not UNSET:
            field_dict["tool_call_id"] = tool_call_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if checksum_sha256 is not UNSET:
            field_dict["checksum_sha256"] = checksum_sha256
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if status is not UNSET:
            field_dict["status"] = status
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until
        if ready_at is not UNSET:
            field_dict["ready_at"] = ready_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        tool_call_id = d.pop("tool_call_id", UNSET)

        kind = d.pop("kind", UNSET)

        name = d.pop("name", UNSET)

        content_type = d.pop("content_type", UNSET)

        checksum_sha256 = d.pop("checksum_sha256", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        status = d.pop("status", UNSET)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

        _ready_at = d.pop("ready_at", UNSET)
        ready_at: datetime.datetime | Unset
        if isinstance(_ready_at, Unset):
            ready_at = UNSET
        else:
            ready_at = isoparse(_ready_at)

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

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        artifact = cls(
            id=id,
            tenant_id=tenant_id,
            task_id=task_id,
            run_id=run_id,
            tool_call_id=tool_call_id,
            kind=kind,
            name=name,
            content_type=content_type,
            checksum_sha256=checksum_sha256,
            size_bytes=size_bytes,
            status=status,
            retention_until=retention_until,
            ready_at=ready_at,
            created_at=created_at,
            updated_at=updated_at,
            policy_scope_id=policy_scope_id,
        )

        artifact.additional_properties = d
        return artifact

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
