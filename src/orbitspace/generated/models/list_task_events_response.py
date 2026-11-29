from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.task_event import TaskEvent


T = TypeVar("T", bound="ListTaskEventsResponse")


@_attrs_define
class ListTaskEventsResponse:
    """
    Attributes:
        events (list[TaskEvent] | Unset):
        next_sequence (str | Unset):
    """

    events: list[TaskEvent] | Unset = UNSET
    next_sequence: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)

        next_sequence = self.next_sequence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if events is not UNSET:
            field_dict["events"] = events
        if next_sequence is not UNSET:
            field_dict["next_sequence"] = next_sequence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_event import TaskEvent

        d = dict(src_dict)
        _events = d.pop("events", UNSET)
        events: list[TaskEvent] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = TaskEvent.from_dict(events_item_data)

                events.append(events_item)

        next_sequence = d.pop("next_sequence", UNSET)

        list_task_events_response = cls(
            events=events,
            next_sequence=next_sequence,
        )

        list_task_events_response.additional_properties = d
        return list_task_events_response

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
