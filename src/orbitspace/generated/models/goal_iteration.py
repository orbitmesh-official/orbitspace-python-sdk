from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoalIteration")


@_attrs_define
class GoalIteration:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        goal_id (str | Unset):
        sequence (int | Unset):
        status (str | Unset):
        coordinator_task_id (str | Unset):
        release_id (str | Unset):
        input_context (str | Unset):
        outcome (str | Unset):
        summary (str | Unset):
        state_version (str | Unset):
        started_at (datetime.datetime | Unset):
        finished_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        workflow_execution_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    sequence: int | Unset = UNSET
    status: str | Unset = UNSET
    coordinator_task_id: str | Unset = UNSET
    release_id: str | Unset = UNSET
    input_context: str | Unset = UNSET
    outcome: str | Unset = UNSET
    summary: str | Unset = UNSET
    state_version: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    workflow_execution_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        goal_id = self.goal_id

        sequence = self.sequence

        status = self.status

        coordinator_task_id = self.coordinator_task_id

        release_id = self.release_id

        input_context = self.input_context

        outcome = self.outcome

        summary = self.summary

        state_version = self.state_version

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        workflow_execution_id = self.workflow_execution_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if status is not UNSET:
            field_dict["status"] = status
        if coordinator_task_id is not UNSET:
            field_dict["coordinator_task_id"] = coordinator_task_id
        if release_id is not UNSET:
            field_dict["release_id"] = release_id
        if input_context is not UNSET:
            field_dict["input_context"] = input_context
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if summary is not UNSET:
            field_dict["summary"] = summary
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if workflow_execution_id is not UNSET:
            field_dict["workflow_execution_id"] = workflow_execution_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        status = d.pop("status", UNSET)

        coordinator_task_id = d.pop("coordinator_task_id", UNSET)

        release_id = d.pop("release_id", UNSET)

        input_context = d.pop("input_context", UNSET)

        outcome = d.pop("outcome", UNSET)

        summary = d.pop("summary", UNSET)

        state_version = d.pop("state_version", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)

        _finished_at = d.pop("finished_at", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = isoparse(_finished_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        workflow_execution_id = d.pop("workflow_execution_id", UNSET)

        goal_iteration = cls(
            id=id,
            tenant_id=tenant_id,
            goal_id=goal_id,
            sequence=sequence,
            status=status,
            coordinator_task_id=coordinator_task_id,
            release_id=release_id,
            input_context=input_context,
            outcome=outcome,
            summary=summary,
            state_version=state_version,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
            workflow_execution_id=workflow_execution_id,
        )

        goal_iteration.additional_properties = d
        return goal_iteration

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
