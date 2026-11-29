from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.goal_event_payload import GoalEventPayload


T = TypeVar("T", bound="GoalEvent")


@_attrs_define
class GoalEvent:
    """
    Attributes:
        event_id (str | Unset):
        schema_version (int | Unset):
        tenant_id (str | Unset):
        goal_id (str | Unset):
        iteration_id (str | Unset):
        sequence (str | Unset):
        type_ (str | Unset):
        occurred_at (datetime.datetime | Unset):
        trace_id (str | Unset):
        payload (GoalEventPayload | Unset):
    """

    event_id: str | Unset = UNSET
    schema_version: int | Unset = UNSET
    tenant_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    iteration_id: str | Unset = UNSET
    sequence: str | Unset = UNSET
    type_: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    trace_id: str | Unset = UNSET
    payload: GoalEventPayload | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_id = self.event_id

        schema_version = self.schema_version

        tenant_id = self.tenant_id

        goal_id = self.goal_id

        iteration_id = self.iteration_id

        sequence = self.sequence

        type_ = self.type_

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        trace_id = self.trace_id

        payload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payload, Unset):
            payload = self.payload.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if iteration_id is not UNSET:
            field_dict["iteration_id"] = iteration_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if type_ is not UNSET:
            field_dict["type"] = type_
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if trace_id is not UNSET:
            field_dict["trace_id"] = trace_id
        if payload is not UNSET:
            field_dict["payload"] = payload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_event_payload import GoalEventPayload

        d = dict(src_dict)
        event_id = d.pop("event_id", UNSET)

        schema_version = d.pop("schema_version", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        iteration_id = d.pop("iteration_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        type_ = d.pop("type", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = isoparse(_occurred_at)

        trace_id = d.pop("trace_id", UNSET)

        _payload = d.pop("payload", UNSET)
        payload: GoalEventPayload | Unset
        if isinstance(_payload, Unset):
            payload = UNSET
        else:
            payload = GoalEventPayload.from_dict(_payload)

        goal_event = cls(
            event_id=event_id,
            schema_version=schema_version,
            tenant_id=tenant_id,
            goal_id=goal_id,
            iteration_id=iteration_id,
            sequence=sequence,
            type_=type_,
            occurred_at=occurred_at,
            trace_id=trace_id,
            payload=payload,
        )

        goal_event.additional_properties = d
        return goal_event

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
