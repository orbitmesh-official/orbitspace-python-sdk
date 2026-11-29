from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAutomationSourceRequest")


@_attrs_define
class CreateAutomationSourceRequest:
    """
    Attributes:
        policy_scope_id (str | Unset):
        name (str | Unset):
        max_backlog (int | Unset):
        retention_hours (int | Unset):
        kind (str | Unset): api (default), schedule, webhook (Standard Webhooks), github. Non-API Sources start paused.
        channel_adapter_id (str | Unset):
    """

    policy_scope_id: str | Unset = UNSET
    name: str | Unset = UNSET
    max_backlog: int | Unset = UNSET
    retention_hours: int | Unset = UNSET
    kind: str | Unset = UNSET
    channel_adapter_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_scope_id = self.policy_scope_id

        name = self.name

        max_backlog = self.max_backlog

        retention_hours = self.retention_hours

        kind = self.kind

        channel_adapter_id = self.channel_adapter_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if name is not UNSET:
            field_dict["name"] = name
        if max_backlog is not UNSET:
            field_dict["max_backlog"] = max_backlog
        if retention_hours is not UNSET:
            field_dict["retention_hours"] = retention_hours
        if kind is not UNSET:
            field_dict["kind"] = kind
        if channel_adapter_id is not UNSET:
            field_dict["channel_adapter_id"] = channel_adapter_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_scope_id = d.pop("policy_scope_id", UNSET)

        name = d.pop("name", UNSET)

        max_backlog = d.pop("max_backlog", UNSET)

        retention_hours = d.pop("retention_hours", UNSET)

        kind = d.pop("kind", UNSET)

        channel_adapter_id = d.pop("channel_adapter_id", UNSET)

        create_automation_source_request = cls(
            policy_scope_id=policy_scope_id,
            name=name,
            max_backlog=max_backlog,
            retention_hours=retention_hours,
            kind=kind,
            channel_adapter_id=channel_adapter_id,
        )

        create_automation_source_request.additional_properties = d
        return create_automation_source_request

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
