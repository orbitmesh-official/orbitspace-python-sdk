from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationSource")


@_attrs_define
class AutomationSource:
    """
    Attributes:
        id (str | Unset):
        policy_scope_id (str | Unset):
        name (str | Unset):
        kind (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        max_backlog (int | Unset):
        retention_hours (int | Unset):
        created_by (str | Unset):
        event_source_uri (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        schedule_version (int | Unset):
        next_fire_at (datetime.datetime | Unset):
        schedule_error_code (str | Unset):
        webhook_version (int | Unset):
        channel_status (str | Unset): Channel connection state is separate from source event admission.
        channel_error_code (str | Unset):
        channel_adapter_id (str | Unset):
    """

    id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    name: str | Unset = UNSET
    kind: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    max_backlog: int | Unset = UNSET
    retention_hours: int | Unset = UNSET
    created_by: str | Unset = UNSET
    event_source_uri: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    schedule_version: int | Unset = UNSET
    next_fire_at: datetime.datetime | Unset = UNSET
    schedule_error_code: str | Unset = UNSET
    webhook_version: int | Unset = UNSET
    channel_status: str | Unset = UNSET
    channel_error_code: str | Unset = UNSET
    channel_adapter_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        policy_scope_id = self.policy_scope_id

        name = self.name

        kind = self.kind

        status = self.status

        state_version = self.state_version

        max_backlog = self.max_backlog

        retention_hours = self.retention_hours

        created_by = self.created_by

        event_source_uri = self.event_source_uri

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        schedule_version = self.schedule_version

        next_fire_at: str | Unset = UNSET
        if not isinstance(self.next_fire_at, Unset):
            next_fire_at = self.next_fire_at.isoformat()

        schedule_error_code = self.schedule_error_code

        webhook_version = self.webhook_version

        channel_status = self.channel_status

        channel_error_code = self.channel_error_code

        channel_adapter_id = self.channel_adapter_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if name is not UNSET:
            field_dict["name"] = name
        if kind is not UNSET:
            field_dict["kind"] = kind
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if max_backlog is not UNSET:
            field_dict["max_backlog"] = max_backlog
        if retention_hours is not UNSET:
            field_dict["retention_hours"] = retention_hours
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if event_source_uri is not UNSET:
            field_dict["event_source_uri"] = event_source_uri
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if schedule_version is not UNSET:
            field_dict["schedule_version"] = schedule_version
        if next_fire_at is not UNSET:
            field_dict["next_fire_at"] = next_fire_at
        if schedule_error_code is not UNSET:
            field_dict["schedule_error_code"] = schedule_error_code
        if webhook_version is not UNSET:
            field_dict["webhook_version"] = webhook_version
        if channel_status is not UNSET:
            field_dict["channel_status"] = channel_status
        if channel_error_code is not UNSET:
            field_dict["channel_error_code"] = channel_error_code
        if channel_adapter_id is not UNSET:
            field_dict["channel_adapter_id"] = channel_adapter_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        name = d.pop("name", UNSET)

        kind = d.pop("kind", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        max_backlog = d.pop("max_backlog", UNSET)

        retention_hours = d.pop("retention_hours", UNSET)

        created_by = d.pop("created_by", UNSET)

        event_source_uri = d.pop("event_source_uri", UNSET)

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

        schedule_version = d.pop("schedule_version", UNSET)

        _next_fire_at = d.pop("next_fire_at", UNSET)
        next_fire_at: datetime.datetime | Unset
        if isinstance(_next_fire_at, Unset):
            next_fire_at = UNSET
        else:
            next_fire_at = isoparse(_next_fire_at)

        schedule_error_code = d.pop("schedule_error_code", UNSET)

        webhook_version = d.pop("webhook_version", UNSET)

        channel_status = d.pop("channel_status", UNSET)

        channel_error_code = d.pop("channel_error_code", UNSET)

        channel_adapter_id = d.pop("channel_adapter_id", UNSET)

        automation_source = cls(
            id=id,
            policy_scope_id=policy_scope_id,
            name=name,
            kind=kind,
            status=status,
            state_version=state_version,
            max_backlog=max_backlog,
            retention_hours=retention_hours,
            created_by=created_by,
            event_source_uri=event_source_uri,
            created_at=created_at,
            updated_at=updated_at,
            schedule_version=schedule_version,
            next_fire_at=next_fire_at,
            schedule_error_code=schedule_error_code,
            webhook_version=webhook_version,
            channel_status=channel_status,
            channel_error_code=channel_error_code,
            channel_adapter_id=channel_adapter_id,
        )

        automation_source.additional_properties = d
        return automation_source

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
