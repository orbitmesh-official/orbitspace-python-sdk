from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateArtifactRequest")


@_attrs_define
class CreateArtifactRequest:
    """
    Attributes:
        artifact_id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        tool_call_id (str | Unset):
        kind (str | Unset):
        name (str | Unset):
        content_type (str | Unset):
        content (str | Unset):
        checksum_sha256 (str | Unset):
        retention_until (datetime.datetime | Unset):
        idempotency_key (str | Unset):
        policy_scope_id (str | Unset): Project policy scope used for an application input staged before a Task
             exists. It is optional when task_id is supplied and must then match it.
    """

    artifact_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    tool_call_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    name: str | Unset = UNSET
    content_type: str | Unset = UNSET
    content: str | Unset = UNSET
    checksum_sha256: str | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        artifact_id = self.artifact_id

        task_id = self.task_id

        run_id = self.run_id

        tool_call_id = self.tool_call_id

        kind = self.kind

        name = self.name

        content_type = self.content_type

        content = self.content

        checksum_sha256 = self.checksum_sha256

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        idempotency_key = self.idempotency_key

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if artifact_id is not UNSET:
            field_dict["artifact_id"] = artifact_id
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
        if content is not UNSET:
            field_dict["content"] = content
        if checksum_sha256 is not UNSET:
            field_dict["checksum_sha256"] = checksum_sha256
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        artifact_id = d.pop("artifact_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        tool_call_id = d.pop("tool_call_id", UNSET)

        kind = d.pop("kind", UNSET)

        name = d.pop("name", UNSET)

        content_type = d.pop("content_type", UNSET)

        content = d.pop("content", UNSET)

        checksum_sha256 = d.pop("checksum_sha256", UNSET)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

        idempotency_key = d.pop("idempotency_key", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        create_artifact_request = cls(
            artifact_id=artifact_id,
            task_id=task_id,
            run_id=run_id,
            tool_call_id=tool_call_id,
            kind=kind,
            name=name,
            content_type=content_type,
            content=content,
            checksum_sha256=checksum_sha256,
            retention_until=retention_until,
            idempotency_key=idempotency_key,
            policy_scope_id=policy_scope_id,
        )

        create_artifact_request.additional_properties = d
        return create_artifact_request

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
