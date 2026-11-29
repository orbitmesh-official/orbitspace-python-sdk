from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_context_progress import ModelContextProgress
    from ..models.task_context_source import TaskContextSource


T = TypeVar("T", bound="TaskProgress")


@_attrs_define
class TaskProgress:
    """
    Attributes:
        last_event_sequence (str | Unset):
        model_round (str | Unset):
        model_round_count (str | Unset):
        model_retry_count (str | Unset):
        model_turn_active (bool | Unset):
        tool_call_count (str | Unset):
        tool_running_count (str | Unset):
        tool_completed_count (str | Unset):
        tool_failed_count (str | Unset):
        approval_count (str | Unset):
        approval_pending_count (str | Unset):
        approval_approved_count (str | Unset):
        approval_denied_count (str | Unset):
        delegation_count (str | Unset):
        delegation_running_count (str | Unset):
        delegation_completed_count (str | Unset):
        delegation_failed_count (str | Unset):
        context (ModelContextProgress | Unset): Last request measurements and compaction provenance; zero without the
            reporting
             flag means unknown. Cumulative consumption remains in TaskStatistics.
        context_sources (list[TaskContextSource] | Unset): Bounded immutable Memory/Skill identities actually returned
            to the model.
             Source content remains behind its authoritative service and authorization.
        context_source_omitted_count (str | Unset):
    """

    last_event_sequence: str | Unset = UNSET
    model_round: str | Unset = UNSET
    model_round_count: str | Unset = UNSET
    model_retry_count: str | Unset = UNSET
    model_turn_active: bool | Unset = UNSET
    tool_call_count: str | Unset = UNSET
    tool_running_count: str | Unset = UNSET
    tool_completed_count: str | Unset = UNSET
    tool_failed_count: str | Unset = UNSET
    approval_count: str | Unset = UNSET
    approval_pending_count: str | Unset = UNSET
    approval_approved_count: str | Unset = UNSET
    approval_denied_count: str | Unset = UNSET
    delegation_count: str | Unset = UNSET
    delegation_running_count: str | Unset = UNSET
    delegation_completed_count: str | Unset = UNSET
    delegation_failed_count: str | Unset = UNSET
    context: ModelContextProgress | Unset = UNSET
    context_sources: list[TaskContextSource] | Unset = UNSET
    context_source_omitted_count: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_event_sequence = self.last_event_sequence

        model_round = self.model_round

        model_round_count = self.model_round_count

        model_retry_count = self.model_retry_count

        model_turn_active = self.model_turn_active

        tool_call_count = self.tool_call_count

        tool_running_count = self.tool_running_count

        tool_completed_count = self.tool_completed_count

        tool_failed_count = self.tool_failed_count

        approval_count = self.approval_count

        approval_pending_count = self.approval_pending_count

        approval_approved_count = self.approval_approved_count

        approval_denied_count = self.approval_denied_count

        delegation_count = self.delegation_count

        delegation_running_count = self.delegation_running_count

        delegation_completed_count = self.delegation_completed_count

        delegation_failed_count = self.delegation_failed_count

        context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        context_sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.context_sources, Unset):
            context_sources = []
            for context_sources_item_data in self.context_sources:
                context_sources_item = context_sources_item_data.to_dict()
                context_sources.append(context_sources_item)

        context_source_omitted_count = self.context_source_omitted_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_event_sequence is not UNSET:
            field_dict["last_event_sequence"] = last_event_sequence
        if model_round is not UNSET:
            field_dict["model_round"] = model_round
        if model_round_count is not UNSET:
            field_dict["model_round_count"] = model_round_count
        if model_retry_count is not UNSET:
            field_dict["model_retry_count"] = model_retry_count
        if model_turn_active is not UNSET:
            field_dict["model_turn_active"] = model_turn_active
        if tool_call_count is not UNSET:
            field_dict["tool_call_count"] = tool_call_count
        if tool_running_count is not UNSET:
            field_dict["tool_running_count"] = tool_running_count
        if tool_completed_count is not UNSET:
            field_dict["tool_completed_count"] = tool_completed_count
        if tool_failed_count is not UNSET:
            field_dict["tool_failed_count"] = tool_failed_count
        if approval_count is not UNSET:
            field_dict["approval_count"] = approval_count
        if approval_pending_count is not UNSET:
            field_dict["approval_pending_count"] = approval_pending_count
        if approval_approved_count is not UNSET:
            field_dict["approval_approved_count"] = approval_approved_count
        if approval_denied_count is not UNSET:
            field_dict["approval_denied_count"] = approval_denied_count
        if delegation_count is not UNSET:
            field_dict["delegation_count"] = delegation_count
        if delegation_running_count is not UNSET:
            field_dict["delegation_running_count"] = delegation_running_count
        if delegation_completed_count is not UNSET:
            field_dict["delegation_completed_count"] = delegation_completed_count
        if delegation_failed_count is not UNSET:
            field_dict["delegation_failed_count"] = delegation_failed_count
        if context is not UNSET:
            field_dict["context"] = context
        if context_sources is not UNSET:
            field_dict["context_sources"] = context_sources
        if context_source_omitted_count is not UNSET:
            field_dict["context_source_omitted_count"] = context_source_omitted_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_context_progress import ModelContextProgress
        from ..models.task_context_source import TaskContextSource

        d = dict(src_dict)
        last_event_sequence = d.pop("last_event_sequence", UNSET)

        model_round = d.pop("model_round", UNSET)

        model_round_count = d.pop("model_round_count", UNSET)

        model_retry_count = d.pop("model_retry_count", UNSET)

        model_turn_active = d.pop("model_turn_active", UNSET)

        tool_call_count = d.pop("tool_call_count", UNSET)

        tool_running_count = d.pop("tool_running_count", UNSET)

        tool_completed_count = d.pop("tool_completed_count", UNSET)

        tool_failed_count = d.pop("tool_failed_count", UNSET)

        approval_count = d.pop("approval_count", UNSET)

        approval_pending_count = d.pop("approval_pending_count", UNSET)

        approval_approved_count = d.pop("approval_approved_count", UNSET)

        approval_denied_count = d.pop("approval_denied_count", UNSET)

        delegation_count = d.pop("delegation_count", UNSET)

        delegation_running_count = d.pop("delegation_running_count", UNSET)

        delegation_completed_count = d.pop("delegation_completed_count", UNSET)

        delegation_failed_count = d.pop("delegation_failed_count", UNSET)

        _context = d.pop("context", UNSET)
        context: ModelContextProgress | Unset
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = ModelContextProgress.from_dict(_context)

        _context_sources = d.pop("context_sources", UNSET)
        context_sources: list[TaskContextSource] | Unset = UNSET
        if _context_sources is not UNSET:
            context_sources = []
            for context_sources_item_data in _context_sources:
                context_sources_item = TaskContextSource.from_dict(
                    context_sources_item_data
                )

                context_sources.append(context_sources_item)

        context_source_omitted_count = d.pop("context_source_omitted_count", UNSET)

        task_progress = cls(
            last_event_sequence=last_event_sequence,
            model_round=model_round,
            model_round_count=model_round_count,
            model_retry_count=model_retry_count,
            model_turn_active=model_turn_active,
            tool_call_count=tool_call_count,
            tool_running_count=tool_running_count,
            tool_completed_count=tool_completed_count,
            tool_failed_count=tool_failed_count,
            approval_count=approval_count,
            approval_pending_count=approval_pending_count,
            approval_approved_count=approval_approved_count,
            approval_denied_count=approval_denied_count,
            delegation_count=delegation_count,
            delegation_running_count=delegation_running_count,
            delegation_completed_count=delegation_completed_count,
            delegation_failed_count=delegation_failed_count,
            context=context,
            context_sources=context_sources,
            context_source_omitted_count=context_source_omitted_count,
        )

        task_progress.additional_properties = d
        return task_progress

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
