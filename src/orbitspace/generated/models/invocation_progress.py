from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvocationProgress")


@_attrs_define
class InvocationProgress:
    """
    Attributes:
        last_event_sequence (str | Unset):
        model_round_count (str | Unset):
        model_retry_count (str | Unset):
        tool_call_count (str | Unset):
        tool_running_count (str | Unset):
        tool_completed_count (str | Unset):
        tool_failed_count (str | Unset):
        approval_pending_count (str | Unset):
        delegation_count (str | Unset):
        delegation_running_count (str | Unset):
        delegation_completed_count (str | Unset):
        delegation_failed_count (str | Unset):
    """

    last_event_sequence: str | Unset = UNSET
    model_round_count: str | Unset = UNSET
    model_retry_count: str | Unset = UNSET
    tool_call_count: str | Unset = UNSET
    tool_running_count: str | Unset = UNSET
    tool_completed_count: str | Unset = UNSET
    tool_failed_count: str | Unset = UNSET
    approval_pending_count: str | Unset = UNSET
    delegation_count: str | Unset = UNSET
    delegation_running_count: str | Unset = UNSET
    delegation_completed_count: str | Unset = UNSET
    delegation_failed_count: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_event_sequence = self.last_event_sequence

        model_round_count = self.model_round_count

        model_retry_count = self.model_retry_count

        tool_call_count = self.tool_call_count

        tool_running_count = self.tool_running_count

        tool_completed_count = self.tool_completed_count

        tool_failed_count = self.tool_failed_count

        approval_pending_count = self.approval_pending_count

        delegation_count = self.delegation_count

        delegation_running_count = self.delegation_running_count

        delegation_completed_count = self.delegation_completed_count

        delegation_failed_count = self.delegation_failed_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_event_sequence is not UNSET:
            field_dict["last_event_sequence"] = last_event_sequence
        if model_round_count is not UNSET:
            field_dict["model_round_count"] = model_round_count
        if model_retry_count is not UNSET:
            field_dict["model_retry_count"] = model_retry_count
        if tool_call_count is not UNSET:
            field_dict["tool_call_count"] = tool_call_count
        if tool_running_count is not UNSET:
            field_dict["tool_running_count"] = tool_running_count
        if tool_completed_count is not UNSET:
            field_dict["tool_completed_count"] = tool_completed_count
        if tool_failed_count is not UNSET:
            field_dict["tool_failed_count"] = tool_failed_count
        if approval_pending_count is not UNSET:
            field_dict["approval_pending_count"] = approval_pending_count
        if delegation_count is not UNSET:
            field_dict["delegation_count"] = delegation_count
        if delegation_running_count is not UNSET:
            field_dict["delegation_running_count"] = delegation_running_count
        if delegation_completed_count is not UNSET:
            field_dict["delegation_completed_count"] = delegation_completed_count
        if delegation_failed_count is not UNSET:
            field_dict["delegation_failed_count"] = delegation_failed_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        last_event_sequence = d.pop("last_event_sequence", UNSET)

        model_round_count = d.pop("model_round_count", UNSET)

        model_retry_count = d.pop("model_retry_count", UNSET)

        tool_call_count = d.pop("tool_call_count", UNSET)

        tool_running_count = d.pop("tool_running_count", UNSET)

        tool_completed_count = d.pop("tool_completed_count", UNSET)

        tool_failed_count = d.pop("tool_failed_count", UNSET)

        approval_pending_count = d.pop("approval_pending_count", UNSET)

        delegation_count = d.pop("delegation_count", UNSET)

        delegation_running_count = d.pop("delegation_running_count", UNSET)

        delegation_completed_count = d.pop("delegation_completed_count", UNSET)

        delegation_failed_count = d.pop("delegation_failed_count", UNSET)

        invocation_progress = cls(
            last_event_sequence=last_event_sequence,
            model_round_count=model_round_count,
            model_retry_count=model_retry_count,
            tool_call_count=tool_call_count,
            tool_running_count=tool_running_count,
            tool_completed_count=tool_completed_count,
            tool_failed_count=tool_failed_count,
            approval_pending_count=approval_pending_count,
            delegation_count=delegation_count,
            delegation_running_count=delegation_running_count,
            delegation_completed_count=delegation_completed_count,
            delegation_failed_count=delegation_failed_count,
        )

        invocation_progress.additional_properties = d
        return invocation_progress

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
