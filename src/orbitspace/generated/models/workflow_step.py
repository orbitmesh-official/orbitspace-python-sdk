from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_invocation_config import ModelInvocationConfig
    from ..models.workflow_retry_policy import WorkflowRetryPolicy
    from ..models.workflow_step_compensation import WorkflowStepCompensation
    from ..models.workflow_step_result_contract import WorkflowStepResultContract


T = TypeVar("T", bound="WorkflowStep")


@_attrs_define
class WorkflowStep:
    """
    Attributes:
        id (str | Unset):
        workflow_execution_id (str | Unset):
        step_key (str | Unset):
        instructions (str | Unset):
        depends_on (list[str] | Unset):
        agent_binding (str | Unset):
        environment_binding (str | Unset):
        approval_policy (str | Unset):
        timeout_seconds (int | Unset):
        agent_version_id (str | Unset):
        environment_version_id (str | Unset):
        workspace_id (str | Unset):
        status (str | Unset):
        task_id (str | Unset):
        failure_code (str | Unset):
        failure_message (str | Unset):
        scheduled_at (datetime.datetime | Unset):
        started_at (datetime.datetime | Unset):
        finished_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        topological_index (int | Unset):
        retry (WorkflowRetryPolicy | Unset):
        attempt (int | Unset):
        task_ids (list[str] | Unset):
        next_attempt_at (datetime.datetime | Unset):
        compensation (WorkflowStepCompensation | Unset):
        policy_scope_id (str | Unset):
        model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
            and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        result_contract (WorkflowStepResultContract | Unset):
        workspace_agent_binding_id (str | Unset):
        participant_bindings (list[str] | Unset): Logical Workspace Agent slots snapshotted as mandatory delegation
            participants.
    """

    id: str | Unset = UNSET
    workflow_execution_id: str | Unset = UNSET
    step_key: str | Unset = UNSET
    instructions: str | Unset = UNSET
    depends_on: list[str] | Unset = UNSET
    agent_binding: str | Unset = UNSET
    environment_binding: str | Unset = UNSET
    approval_policy: str | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    status: str | Unset = UNSET
    task_id: str | Unset = UNSET
    failure_code: str | Unset = UNSET
    failure_message: str | Unset = UNSET
    scheduled_at: datetime.datetime | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    topological_index: int | Unset = UNSET
    retry: WorkflowRetryPolicy | Unset = UNSET
    attempt: int | Unset = UNSET
    task_ids: list[str] | Unset = UNSET
    next_attempt_at: datetime.datetime | Unset = UNSET
    compensation: WorkflowStepCompensation | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    result_contract: WorkflowStepResultContract | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    participant_bindings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workflow_execution_id = self.workflow_execution_id

        step_key = self.step_key

        instructions = self.instructions

        depends_on: list[str] | Unset = UNSET
        if not isinstance(self.depends_on, Unset):
            depends_on = self.depends_on

        agent_binding = self.agent_binding

        environment_binding = self.environment_binding

        approval_policy = self.approval_policy

        timeout_seconds = self.timeout_seconds

        agent_version_id = self.agent_version_id

        environment_version_id = self.environment_version_id

        workspace_id = self.workspace_id

        status = self.status

        task_id = self.task_id

        failure_code = self.failure_code

        failure_message = self.failure_message

        scheduled_at: str | Unset = UNSET
        if not isinstance(self.scheduled_at, Unset):
            scheduled_at = self.scheduled_at.isoformat()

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

        topological_index = self.topological_index

        retry: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retry, Unset):
            retry = self.retry.to_dict()

        attempt = self.attempt

        task_ids: list[str] | Unset = UNSET
        if not isinstance(self.task_ids, Unset):
            task_ids = self.task_ids

        next_attempt_at: str | Unset = UNSET
        if not isinstance(self.next_attempt_at, Unset):
            next_attempt_at = self.next_attempt_at.isoformat()

        compensation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.compensation, Unset):
            compensation = self.compensation.to_dict()

        policy_scope_id = self.policy_scope_id

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        result_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result_contract, Unset):
            result_contract = self.result_contract.to_dict()

        workspace_agent_binding_id = self.workspace_agent_binding_id

        participant_bindings: list[str] | Unset = UNSET
        if not isinstance(self.participant_bindings, Unset):
            participant_bindings = self.participant_bindings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if workflow_execution_id is not UNSET:
            field_dict["workflow_execution_id"] = workflow_execution_id
        if step_key is not UNSET:
            field_dict["step_key"] = step_key
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if depends_on is not UNSET:
            field_dict["depends_on"] = depends_on
        if agent_binding is not UNSET:
            field_dict["agent_binding"] = agent_binding
        if environment_binding is not UNSET:
            field_dict["environment_binding"] = environment_binding
        if approval_policy is not UNSET:
            field_dict["approval_policy"] = approval_policy
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if status is not UNSET:
            field_dict["status"] = status
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if failure_message is not UNSET:
            field_dict["failure_message"] = failure_message
        if scheduled_at is not UNSET:
            field_dict["scheduled_at"] = scheduled_at
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if topological_index is not UNSET:
            field_dict["topological_index"] = topological_index
        if retry is not UNSET:
            field_dict["retry"] = retry
        if attempt is not UNSET:
            field_dict["attempt"] = attempt
        if task_ids is not UNSET:
            field_dict["task_ids"] = task_ids
        if next_attempt_at is not UNSET:
            field_dict["next_attempt_at"] = next_attempt_at
        if compensation is not UNSET:
            field_dict["compensation"] = compensation
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if result_contract is not UNSET:
            field_dict["result_contract"] = result_contract
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if participant_bindings is not UNSET:
            field_dict["participant_bindings"] = participant_bindings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig
        from ..models.workflow_retry_policy import WorkflowRetryPolicy
        from ..models.workflow_step_compensation import WorkflowStepCompensation
        from ..models.workflow_step_result_contract import WorkflowStepResultContract

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        workflow_execution_id = d.pop("workflow_execution_id", UNSET)

        step_key = d.pop("step_key", UNSET)

        instructions = d.pop("instructions", UNSET)

        depends_on = cast(list[str], d.pop("depends_on", UNSET))

        agent_binding = d.pop("agent_binding", UNSET)

        environment_binding = d.pop("environment_binding", UNSET)

        approval_policy = d.pop("approval_policy", UNSET)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        status = d.pop("status", UNSET)

        task_id = d.pop("task_id", UNSET)

        failure_code = d.pop("failure_code", UNSET)

        failure_message = d.pop("failure_message", UNSET)

        _scheduled_at = d.pop("scheduled_at", UNSET)
        scheduled_at: datetime.datetime | Unset
        if isinstance(_scheduled_at, Unset):
            scheduled_at = UNSET
        else:
            scheduled_at = isoparse(_scheduled_at)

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

        topological_index = d.pop("topological_index", UNSET)

        _retry = d.pop("retry", UNSET)
        retry: WorkflowRetryPolicy | Unset
        if isinstance(_retry, Unset):
            retry = UNSET
        else:
            retry = WorkflowRetryPolicy.from_dict(_retry)

        attempt = d.pop("attempt", UNSET)

        task_ids = cast(list[str], d.pop("task_ids", UNSET))

        _next_attempt_at = d.pop("next_attempt_at", UNSET)
        next_attempt_at: datetime.datetime | Unset
        if isinstance(_next_attempt_at, Unset):
            next_attempt_at = UNSET
        else:
            next_attempt_at = isoparse(_next_attempt_at)

        _compensation = d.pop("compensation", UNSET)
        compensation: WorkflowStepCompensation | Unset
        if isinstance(_compensation, Unset):
            compensation = UNSET
        else:
            compensation = WorkflowStepCompensation.from_dict(_compensation)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        _result_contract = d.pop("result_contract", UNSET)
        result_contract: WorkflowStepResultContract | Unset
        if isinstance(_result_contract, Unset):
            result_contract = UNSET
        else:
            result_contract = WorkflowStepResultContract.from_dict(_result_contract)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        participant_bindings = cast(list[str], d.pop("participant_bindings", UNSET))

        workflow_step = cls(
            id=id,
            workflow_execution_id=workflow_execution_id,
            step_key=step_key,
            instructions=instructions,
            depends_on=depends_on,
            agent_binding=agent_binding,
            environment_binding=environment_binding,
            approval_policy=approval_policy,
            timeout_seconds=timeout_seconds,
            agent_version_id=agent_version_id,
            environment_version_id=environment_version_id,
            workspace_id=workspace_id,
            status=status,
            task_id=task_id,
            failure_code=failure_code,
            failure_message=failure_message,
            scheduled_at=scheduled_at,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
            topological_index=topological_index,
            retry=retry,
            attempt=attempt,
            task_ids=task_ids,
            next_attempt_at=next_attempt_at,
            compensation=compensation,
            policy_scope_id=policy_scope_id,
            model_config=model_config,
            result_contract=result_contract,
            workspace_agent_binding_id=workspace_agent_binding_id,
            participant_bindings=participant_bindings,
        )

        workflow_step.additional_properties = d
        return workflow_step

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
