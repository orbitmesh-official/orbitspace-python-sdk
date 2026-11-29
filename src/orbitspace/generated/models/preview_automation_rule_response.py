from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewAutomationRuleResponse")


@_attrs_define
class PreviewAutomationRuleResponse:
    """
    Attributes:
        matched (bool | Unset):
        reason (str | Unset):
        condition_index (int | Unset):
        mapped_input_json (str | Unset):
        target_input_validated (bool | Unset):
    """

    matched: bool | Unset = UNSET
    reason: str | Unset = UNSET
    condition_index: int | Unset = UNSET
    mapped_input_json: str | Unset = UNSET
    target_input_validated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        matched = self.matched

        reason = self.reason

        condition_index = self.condition_index

        mapped_input_json = self.mapped_input_json

        target_input_validated = self.target_input_validated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if matched is not UNSET:
            field_dict["matched"] = matched
        if reason is not UNSET:
            field_dict["reason"] = reason
        if condition_index is not UNSET:
            field_dict["condition_index"] = condition_index
        if mapped_input_json is not UNSET:
            field_dict["mapped_input_json"] = mapped_input_json
        if target_input_validated is not UNSET:
            field_dict["target_input_validated"] = target_input_validated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        matched = d.pop("matched", UNSET)

        reason = d.pop("reason", UNSET)

        condition_index = d.pop("condition_index", UNSET)

        mapped_input_json = d.pop("mapped_input_json", UNSET)

        target_input_validated = d.pop("target_input_validated", UNSET)

        preview_automation_rule_response = cls(
            matched=matched,
            reason=reason,
            condition_index=condition_index,
            mapped_input_json=mapped_input_json,
            target_input_validated=target_input_validated,
        )

        preview_automation_rule_response.additional_properties = d
        return preview_automation_rule_response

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
