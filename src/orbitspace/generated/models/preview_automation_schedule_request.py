from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewAutomationScheduleRequest")


@_attrs_define
class PreviewAutomationScheduleRequest:
    """
    Attributes:
        policy_scope_id (str | Unset):
        definition_json (str | Unset):
        after (datetime.datetime | Unset):
    """

    policy_scope_id: str | Unset = UNSET
    definition_json: str | Unset = UNSET
    after: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_scope_id = self.policy_scope_id

        definition_json = self.definition_json

        after: str | Unset = UNSET
        if not isinstance(self.after, Unset):
            after = self.after.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if definition_json is not UNSET:
            field_dict["definition_json"] = definition_json
        if after is not UNSET:
            field_dict["after"] = after

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_scope_id = d.pop("policy_scope_id", UNSET)

        definition_json = d.pop("definition_json", UNSET)

        _after = d.pop("after", UNSET)
        after: datetime.datetime | Unset
        if isinstance(_after, Unset):
            after = UNSET
        else:
            after = isoparse(_after)

        preview_automation_schedule_request = cls(
            policy_scope_id=policy_scope_id,
            definition_json=definition_json,
            after=after,
        )

        preview_automation_schedule_request.additional_properties = d
        return preview_automation_schedule_request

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
