from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewAutomationRuleRequest")


@_attrs_define
class PreviewAutomationRuleRequest:
    """
    Attributes:
        source_id (str | Unset):
        rule_json (str | Unset):
        event_json (str | Unset):
        input_mapping_json (str | Unset):
        deployment_id (str | Unset):
    """

    source_id: str | Unset = UNSET
    rule_json: str | Unset = UNSET
    event_json: str | Unset = UNSET
    input_mapping_json: str | Unset = UNSET
    deployment_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        rule_json = self.rule_json

        event_json = self.event_json

        input_mapping_json = self.input_mapping_json

        deployment_id = self.deployment_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if rule_json is not UNSET:
            field_dict["rule_json"] = rule_json
        if event_json is not UNSET:
            field_dict["event_json"] = event_json
        if input_mapping_json is not UNSET:
            field_dict["input_mapping_json"] = input_mapping_json
        if deployment_id is not UNSET:
            field_dict["deployment_id"] = deployment_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        rule_json = d.pop("rule_json", UNSET)

        event_json = d.pop("event_json", UNSET)

        input_mapping_json = d.pop("input_mapping_json", UNSET)

        deployment_id = d.pop("deployment_id", UNSET)

        preview_automation_rule_request = cls(
            source_id=source_id,
            rule_json=rule_json,
            event_json=event_json,
            input_mapping_json=input_mapping_json,
            deployment_id=deployment_id,
        )

        preview_automation_rule_request.additional_properties = d
        return preview_automation_rule_request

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
