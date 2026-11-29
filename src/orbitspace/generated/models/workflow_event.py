from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow_event_payload import WorkflowEventPayload


T = TypeVar("T", bound="WorkflowEvent")


@_attrs_define
class WorkflowEvent:
    """
    Attributes:
        event_id (str | Unset):
        schema_version (int | Unset):
        type_ (str | Unset):
        tenant_id (str | Unset):
        workflow_execution_id (str | Unset):
        step_key (str | Unset):
        task_id (str | Unset):
        sequence (str | Unset):
        occurred_at (datetime.datetime | Unset):
        trace_id (str | Unset):
        payload (WorkflowEventPayload | Unset):
    """

    event_id: str | Unset = UNSET
    schema_version: int | Unset = UNSET
    type_: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workflow_execution_id: str | Unset = UNSET
    step_key: str | Unset = UNSET
    task_id: str | Unset = UNSET
    sequence: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    trace_id: str | Unset = UNSET
    payload: WorkflowEventPayload | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_id = self.event_id

        schema_version = self.schema_version

        type_ = self.type_

        tenant_id = self.tenant_id

        workflow_execution_id = self.workflow_execution_id

        step_key = self.step_key

        task_id = self.task_id

        sequence = self.sequence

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
        if type_ is not UNSET:
            field_dict["type"] = type_
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if workflow_execution_id is not UNSET:
            field_dict["workflow_execution_id"] = workflow_execution_id
        if step_key is not UNSET:
            field_dict["step_key"] = step_key
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if trace_id is not UNSET:
            field_dict["trace_id"] = trace_id
        if payload is not UNSET:
            field_dict["payload"] = payload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_event_payload import WorkflowEventPayload

        d = dict(src_dict)
        event_id = d.pop("event_id", UNSET)

        schema_version = d.pop("schema_version", UNSET)

        type_ = d.pop("type", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workflow_execution_id = d.pop("workflow_execution_id", UNSET)

        step_key = d.pop("step_key", UNSET)

        task_id = d.pop("task_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = isoparse(_occurred_at)

        trace_id = d.pop("trace_id", UNSET)

        _payload = d.pop("payload", UNSET)
        payload: WorkflowEventPayload | Unset
        if isinstance(_payload, Unset):
            payload = UNSET
        else:
            payload = WorkflowEventPayload.from_dict(_payload)

        workflow_event = cls(
            event_id=event_id,
            schema_version=schema_version,
            type_=type_,
            tenant_id=tenant_id,
            workflow_execution_id=workflow_execution_id,
            step_key=step_key,
            task_id=task_id,
            sequence=sequence,
            occurred_at=occurred_at,
            trace_id=trace_id,
            payload=payload,
        )

        workflow_event.additional_properties = d
        return workflow_event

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
