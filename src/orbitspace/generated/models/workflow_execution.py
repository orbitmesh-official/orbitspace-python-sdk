from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.task_initiator import TaskInitiator
    from ..models.workflow_step import WorkflowStep


T = TypeVar("T", bound="WorkflowExecution")


@_attrs_define
class WorkflowExecution:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        registry_version_id (str | Unset):
        workspace_id (str | Unset):
        workflow_content_digest (str | Unset):
        input_ (str | Unset):
        priority (int | Unset):
        max_parallelism (int | Unset):
        failure_policy (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        failure_code (str | Unset):
        failure_message (str | Unset):
        started_at (datetime.datetime | Unset):
        finished_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        steps (list[WorkflowStep] | Unset):
        last_event_sequence (str | Unset):
        policy_scope_id (str | Unset):
        approval_mode (str | Unset):
        goal_id (str | Unset):
        initiator (TaskInitiator | Unset):
        input_summary (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    workflow_content_digest: str | Unset = UNSET
    input_: str | Unset = UNSET
    priority: int | Unset = UNSET
    max_parallelism: int | Unset = UNSET
    failure_policy: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    failure_code: str | Unset = UNSET
    failure_message: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    steps: list[WorkflowStep] | Unset = UNSET
    last_event_sequence: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    approval_mode: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    initiator: TaskInitiator | Unset = UNSET
    input_summary: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        registry_version_id = self.registry_version_id

        workspace_id = self.workspace_id

        workflow_content_digest = self.workflow_content_digest

        input_ = self.input_

        priority = self.priority

        max_parallelism = self.max_parallelism

        failure_policy = self.failure_policy

        status = self.status

        state_version = self.state_version

        failure_code = self.failure_code

        failure_message = self.failure_message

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

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        last_event_sequence = self.last_event_sequence

        policy_scope_id = self.policy_scope_id

        approval_mode = self.approval_mode

        goal_id = self.goal_id

        initiator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.initiator, Unset):
            initiator = self.initiator.to_dict()

        input_summary = self.input_summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if workflow_content_digest is not UNSET:
            field_dict["workflow_content_digest"] = workflow_content_digest
        if input_ is not UNSET:
            field_dict["input"] = input_
        if priority is not UNSET:
            field_dict["priority"] = priority
        if max_parallelism is not UNSET:
            field_dict["max_parallelism"] = max_parallelism
        if failure_policy is not UNSET:
            field_dict["failure_policy"] = failure_policy
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if failure_message is not UNSET:
            field_dict["failure_message"] = failure_message
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if steps is not UNSET:
            field_dict["steps"] = steps
        if last_event_sequence is not UNSET:
            field_dict["last_event_sequence"] = last_event_sequence
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if approval_mode is not UNSET:
            field_dict["approval_mode"] = approval_mode
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if initiator is not UNSET:
            field_dict["initiator"] = initiator
        if input_summary is not UNSET:
            field_dict["input_summary"] = input_summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_initiator import TaskInitiator
        from ..models.workflow_step import WorkflowStep

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        workflow_content_digest = d.pop("workflow_content_digest", UNSET)

        input_ = d.pop("input", UNSET)

        priority = d.pop("priority", UNSET)

        max_parallelism = d.pop("max_parallelism", UNSET)

        failure_policy = d.pop("failure_policy", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        failure_code = d.pop("failure_code", UNSET)

        failure_message = d.pop("failure_message", UNSET)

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

        _steps = d.pop("steps", UNSET)
        steps: list[WorkflowStep] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = WorkflowStep.from_dict(steps_item_data)

                steps.append(steps_item)

        last_event_sequence = d.pop("last_event_sequence", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        approval_mode = d.pop("approval_mode", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        _initiator = d.pop("initiator", UNSET)
        initiator: TaskInitiator | Unset
        if isinstance(_initiator, Unset):
            initiator = UNSET
        else:
            initiator = TaskInitiator.from_dict(_initiator)

        input_summary = d.pop("input_summary", UNSET)

        workflow_execution = cls(
            id=id,
            tenant_id=tenant_id,
            registry_version_id=registry_version_id,
            workspace_id=workspace_id,
            workflow_content_digest=workflow_content_digest,
            input_=input_,
            priority=priority,
            max_parallelism=max_parallelism,
            failure_policy=failure_policy,
            status=status,
            state_version=state_version,
            failure_code=failure_code,
            failure_message=failure_message,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
            steps=steps,
            last_event_sequence=last_event_sequence,
            policy_scope_id=policy_scope_id,
            approval_mode=approval_mode,
            goal_id=goal_id,
            initiator=initiator,
            input_summary=input_summary,
        )

        workflow_execution.additional_properties = d
        return workflow_execution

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
