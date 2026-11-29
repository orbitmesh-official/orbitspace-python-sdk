from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishAutomationScheduleRequest")


@_attrs_define
class PublishAutomationScheduleRequest:
    """
    Attributes:
        source_id (str | Unset):
        definition_json (str | Unset):
        expected_state_version (str | Unset):
    """

    source_id: str | Unset = UNSET
    definition_json: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        definition_json = self.definition_json

        expected_state_version = self.expected_state_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if definition_json is not UNSET:
            field_dict["definition_json"] = definition_json
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        definition_json = d.pop("definition_json", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        publish_automation_schedule_request = cls(
            source_id=source_id,
            definition_json=definition_json,
            expected_state_version=expected_state_version,
        )

        publish_automation_schedule_request.additional_properties = d
        return publish_automation_schedule_request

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
