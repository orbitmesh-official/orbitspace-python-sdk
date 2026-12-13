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
    from ..models.repository_change_set import RepositoryChangeSet
    from ..models.skill_invocation import SkillInvocation
    from ..models.task_initiator import TaskInitiator
    from ..models.task_participant import TaskParticipant
    from ..models.task_platform_operation import TaskPlatformOperation
    from ..models.task_progress import TaskProgress
    from ..models.task_repository_checkout import TaskRepositoryCheckout
    from ..models.task_result_contract import TaskResultContract
    from ..models.task_statistics import TaskStatistics
    from ..models.work_contract import WorkContract
    from ..models.work_contract_outcome import WorkContractOutcome


T = TypeVar("T", bound="Task")


@_attrs_define
class Task:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        agent_version_id (str | Unset):
        workspace_id (str | Unset):
        input_ (str | Unset):
        status (str | Unset):
        priority (int | Unset):
        state_version (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        environment_version_id (str | Unset):
        parent_task_id (str | Unset):
        parent_run_id (str | Unset):
        delegation_id (str | Unset):
        delegation_depth (int | Unset):
        policy_scope_id (str | Unset):
        model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
            and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        participants (list[TaskParticipant] | Unset):
        conversation_id (str | Unset): Top-level Chat conversation. A conversation may contain Tasks that use
             different Workspaces.
        workspace_agent_binding_id (str | Unset): The immutable executable Agent/Environment member selected from the
             Workspace team for this Task.
        result_contract (TaskResultContract | Unset): Immutable JSON Schema for the Task's complete final response. When
            set,
             Runtime completion is rejected unless final_output is one JSON value that
             satisfies the schema.
        approval_mode (str | Unset):
        goal_id (str | Unset): Present for every Task created as part of a long-running Goal, including
             delegated and Workflow step Tasks.
        execution_input (str | Unset): Immutable input executed by the Agent Runtime. For a direct Chat turn the
             Control Plane derives this from the conversation history and the raw input.
        progress (TaskProgress | Unset):
        input_artifact_ids (list[str] | Unset): Immutable user-supplied files materialized into the Runtime Workspace.
        worktree_id (str | Unset): Mutable filesystem branch used by this Task. workspace_id remains the
             collaboration, authorization and shared-memory boundary.
        statistics (TaskStatistics | Unset):
        repository_checkouts (list[TaskRepositoryCheckout] | Unset): Immutable repository inputs captured when the Task
            is admitted.
        repository_change_sets (list[RepositoryChangeSet] | Unset): Reviewable Git results captured from the terminal
            Run. These records are
             durable even when the Runtime sandbox and its local .git directory are gone.
        initiator (TaskInitiator | Unset):
        input_summary (str | Unset): Short plain-text input for list views; the full input is available via GetTask.
        inference_only (bool | Unset): Service-derived bounded model task with no tools, memory or delegation.
        handoff_required (bool | Unset): Output-only: requires a Worker capable of materializing the pinned handoff.
        input_requests_used (bool | Unset):
        skill_invocations (list[SkillInvocation] | Unset):
        work_contract (WorkContract | Unset):
        work_contract_outcome (WorkContractOutcome | Unset):
        platform_operation (TaskPlatformOperation | Unset):
        cost_budget_microunits (str | Unset): Explicit Task ceiling covers all attempts and delegated descendants.
             Currency is fixed at admission from the accepted tenant-charge price.
        cost_budget_currency (str | Unset):
        conversation_mode (str | Unset): Console conversation category: chat, work or build. Empty for legacy records.
        source_conversation_id (str | Unset): Optional provenance only. Does not import history, permissions or files.
        build_project_id (str | Unset): Root Build conversation shared by the project's independent threads.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    input_: str | Unset = UNSET
    status: str | Unset = UNSET
    priority: int | Unset = UNSET
    state_version: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    parent_task_id: str | Unset = UNSET
    parent_run_id: str | Unset = UNSET
    delegation_id: str | Unset = UNSET
    delegation_depth: int | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    participants: list[TaskParticipant] | Unset = UNSET
    conversation_id: str | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    result_contract: TaskResultContract | Unset = UNSET
    approval_mode: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    execution_input: str | Unset = UNSET
    progress: TaskProgress | Unset = UNSET
    input_artifact_ids: list[str] | Unset = UNSET
    worktree_id: str | Unset = UNSET
    statistics: TaskStatistics | Unset = UNSET
    repository_checkouts: list[TaskRepositoryCheckout] | Unset = UNSET
    repository_change_sets: list[RepositoryChangeSet] | Unset = UNSET
    initiator: TaskInitiator | Unset = UNSET
    input_summary: str | Unset = UNSET
    inference_only: bool | Unset = UNSET
    handoff_required: bool | Unset = UNSET
    input_requests_used: bool | Unset = UNSET
    skill_invocations: list[SkillInvocation] | Unset = UNSET
    work_contract: WorkContract | Unset = UNSET
    work_contract_outcome: WorkContractOutcome | Unset = UNSET
    platform_operation: TaskPlatformOperation | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    conversation_mode: str | Unset = UNSET
    source_conversation_id: str | Unset = UNSET
    build_project_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        agent_version_id = self.agent_version_id

        workspace_id = self.workspace_id

        input_ = self.input_

        status = self.status

        priority = self.priority

        state_version = self.state_version

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        environment_version_id = self.environment_version_id

        parent_task_id = self.parent_task_id

        parent_run_id = self.parent_run_id

        delegation_id = self.delegation_id

        delegation_depth = self.delegation_depth

        policy_scope_id = self.policy_scope_id

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        participants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.participants, Unset):
            participants = []
            for participants_item_data in self.participants:
                participants_item = participants_item_data.to_dict()
                participants.append(participants_item)

        conversation_id = self.conversation_id

        workspace_agent_binding_id = self.workspace_agent_binding_id

        result_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result_contract, Unset):
            result_contract = self.result_contract.to_dict()

        approval_mode = self.approval_mode

        goal_id = self.goal_id

        execution_input = self.execution_input

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        input_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.input_artifact_ids, Unset):
            input_artifact_ids = self.input_artifact_ids

        worktree_id = self.worktree_id

        statistics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.statistics, Unset):
            statistics = self.statistics.to_dict()

        repository_checkouts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.repository_checkouts, Unset):
            repository_checkouts = []
            for repository_checkouts_item_data in self.repository_checkouts:
                repository_checkouts_item = repository_checkouts_item_data.to_dict()
                repository_checkouts.append(repository_checkouts_item)

        repository_change_sets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.repository_change_sets, Unset):
            repository_change_sets = []
            for repository_change_sets_item_data in self.repository_change_sets:
                repository_change_sets_item = repository_change_sets_item_data.to_dict()
                repository_change_sets.append(repository_change_sets_item)

        initiator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.initiator, Unset):
            initiator = self.initiator.to_dict()

        input_summary = self.input_summary

        inference_only = self.inference_only

        handoff_required = self.handoff_required

        input_requests_used = self.input_requests_used

        skill_invocations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skill_invocations, Unset):
            skill_invocations = []
            for skill_invocations_item_data in self.skill_invocations:
                skill_invocations_item = skill_invocations_item_data.to_dict()
                skill_invocations.append(skill_invocations_item)

        work_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work_contract, Unset):
            work_contract = self.work_contract.to_dict()

        work_contract_outcome: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work_contract_outcome, Unset):
            work_contract_outcome = self.work_contract_outcome.to_dict()

        platform_operation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.platform_operation, Unset):
            platform_operation = self.platform_operation.to_dict()

        cost_budget_microunits = self.cost_budget_microunits

        cost_budget_currency = self.cost_budget_currency

        conversation_mode = self.conversation_mode

        source_conversation_id = self.source_conversation_id

        build_project_id = self.build_project_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if input_ is not UNSET:
            field_dict["input"] = input_
        if status is not UNSET:
            field_dict["status"] = status
        if priority is not UNSET:
            field_dict["priority"] = priority
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if parent_task_id is not UNSET:
            field_dict["parent_task_id"] = parent_task_id
        if parent_run_id is not UNSET:
            field_dict["parent_run_id"] = parent_run_id
        if delegation_id is not UNSET:
            field_dict["delegation_id"] = delegation_id
        if delegation_depth is not UNSET:
            field_dict["delegation_depth"] = delegation_depth
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if participants is not UNSET:
            field_dict["participants"] = participants
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if result_contract is not UNSET:
            field_dict["result_contract"] = result_contract
        if approval_mode is not UNSET:
            field_dict["approval_mode"] = approval_mode
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if execution_input is not UNSET:
            field_dict["execution_input"] = execution_input
        if progress is not UNSET:
            field_dict["progress"] = progress
        if input_artifact_ids is not UNSET:
            field_dict["input_artifact_ids"] = input_artifact_ids
        if worktree_id is not UNSET:
            field_dict["worktree_id"] = worktree_id
        if statistics is not UNSET:
            field_dict["statistics"] = statistics
        if repository_checkouts is not UNSET:
            field_dict["repository_checkouts"] = repository_checkouts
        if repository_change_sets is not UNSET:
            field_dict["repository_change_sets"] = repository_change_sets
        if initiator is not UNSET:
            field_dict["initiator"] = initiator
        if input_summary is not UNSET:
            field_dict["input_summary"] = input_summary
        if inference_only is not UNSET:
            field_dict["inference_only"] = inference_only
        if handoff_required is not UNSET:
            field_dict["handoff_required"] = handoff_required
        if input_requests_used is not UNSET:
            field_dict["input_requests_used"] = input_requests_used
        if skill_invocations is not UNSET:
            field_dict["skill_invocations"] = skill_invocations
        if work_contract is not UNSET:
            field_dict["work_contract"] = work_contract
        if work_contract_outcome is not UNSET:
            field_dict["work_contract_outcome"] = work_contract_outcome
        if platform_operation is not UNSET:
            field_dict["platform_operation"] = platform_operation
        if cost_budget_microunits is not UNSET:
            field_dict["cost_budget_microunits"] = cost_budget_microunits
        if cost_budget_currency is not UNSET:
            field_dict["cost_budget_currency"] = cost_budget_currency
        if conversation_mode is not UNSET:
            field_dict["conversation_mode"] = conversation_mode
        if source_conversation_id is not UNSET:
            field_dict["source_conversation_id"] = source_conversation_id
        if build_project_id is not UNSET:
            field_dict["build_project_id"] = build_project_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig
        from ..models.repository_change_set import RepositoryChangeSet
        from ..models.skill_invocation import SkillInvocation
        from ..models.task_initiator import TaskInitiator
        from ..models.task_participant import TaskParticipant
        from ..models.task_platform_operation import TaskPlatformOperation
        from ..models.task_progress import TaskProgress
        from ..models.task_repository_checkout import TaskRepositoryCheckout
        from ..models.task_result_contract import TaskResultContract
        from ..models.task_statistics import TaskStatistics
        from ..models.work_contract import WorkContract
        from ..models.work_contract_outcome import WorkContractOutcome

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        input_ = d.pop("input", UNSET)

        status = d.pop("status", UNSET)

        priority = d.pop("priority", UNSET)

        state_version = d.pop("state_version", UNSET)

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

        environment_version_id = d.pop("environment_version_id", UNSET)

        parent_task_id = d.pop("parent_task_id", UNSET)

        parent_run_id = d.pop("parent_run_id", UNSET)

        delegation_id = d.pop("delegation_id", UNSET)

        delegation_depth = d.pop("delegation_depth", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        _participants = d.pop("participants", UNSET)
        participants: list[TaskParticipant] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = TaskParticipant.from_dict(participants_item_data)

                participants.append(participants_item)

        conversation_id = d.pop("conversation_id", UNSET)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        _result_contract = d.pop("result_contract", UNSET)
        result_contract: TaskResultContract | Unset
        if isinstance(_result_contract, Unset):
            result_contract = UNSET
        else:
            result_contract = TaskResultContract.from_dict(_result_contract)

        approval_mode = d.pop("approval_mode", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        execution_input = d.pop("execution_input", UNSET)

        _progress = d.pop("progress", UNSET)
        progress: TaskProgress | Unset
        if isinstance(_progress, Unset):
            progress = UNSET
        else:
            progress = TaskProgress.from_dict(_progress)

        input_artifact_ids = cast(list[str], d.pop("input_artifact_ids", UNSET))

        worktree_id = d.pop("worktree_id", UNSET)

        _statistics = d.pop("statistics", UNSET)
        statistics: TaskStatistics | Unset
        if isinstance(_statistics, Unset):
            statistics = UNSET
        else:
            statistics = TaskStatistics.from_dict(_statistics)

        _repository_checkouts = d.pop("repository_checkouts", UNSET)
        repository_checkouts: list[TaskRepositoryCheckout] | Unset = UNSET
        if _repository_checkouts is not UNSET:
            repository_checkouts = []
            for repository_checkouts_item_data in _repository_checkouts:
                repository_checkouts_item = TaskRepositoryCheckout.from_dict(
                    repository_checkouts_item_data
                )

                repository_checkouts.append(repository_checkouts_item)

        _repository_change_sets = d.pop("repository_change_sets", UNSET)
        repository_change_sets: list[RepositoryChangeSet] | Unset = UNSET
        if _repository_change_sets is not UNSET:
            repository_change_sets = []
            for repository_change_sets_item_data in _repository_change_sets:
                repository_change_sets_item = RepositoryChangeSet.from_dict(
                    repository_change_sets_item_data
                )

                repository_change_sets.append(repository_change_sets_item)

        _initiator = d.pop("initiator", UNSET)
        initiator: TaskInitiator | Unset
        if isinstance(_initiator, Unset):
            initiator = UNSET
        else:
            initiator = TaskInitiator.from_dict(_initiator)

        input_summary = d.pop("input_summary", UNSET)

        inference_only = d.pop("inference_only", UNSET)

        handoff_required = d.pop("handoff_required", UNSET)

        input_requests_used = d.pop("input_requests_used", UNSET)

        _skill_invocations = d.pop("skill_invocations", UNSET)
        skill_invocations: list[SkillInvocation] | Unset = UNSET
        if _skill_invocations is not UNSET:
            skill_invocations = []
            for skill_invocations_item_data in _skill_invocations:
                skill_invocations_item = SkillInvocation.from_dict(
                    skill_invocations_item_data
                )

                skill_invocations.append(skill_invocations_item)

        _work_contract = d.pop("work_contract", UNSET)
        work_contract: WorkContract | Unset
        if isinstance(_work_contract, Unset):
            work_contract = UNSET
        else:
            work_contract = WorkContract.from_dict(_work_contract)

        _work_contract_outcome = d.pop("work_contract_outcome", UNSET)
        work_contract_outcome: WorkContractOutcome | Unset
        if isinstance(_work_contract_outcome, Unset):
            work_contract_outcome = UNSET
        else:
            work_contract_outcome = WorkContractOutcome.from_dict(
                _work_contract_outcome
            )

        _platform_operation = d.pop("platform_operation", UNSET)
        platform_operation: TaskPlatformOperation | Unset
        if isinstance(_platform_operation, Unset):
            platform_operation = UNSET
        else:
            platform_operation = TaskPlatformOperation.from_dict(_platform_operation)

        cost_budget_microunits = d.pop("cost_budget_microunits", UNSET)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        conversation_mode = d.pop("conversation_mode", UNSET)

        source_conversation_id = d.pop("source_conversation_id", UNSET)

        build_project_id = d.pop("build_project_id", UNSET)

        task = cls(
            id=id,
            tenant_id=tenant_id,
            agent_version_id=agent_version_id,
            workspace_id=workspace_id,
            input_=input_,
            status=status,
            priority=priority,
            state_version=state_version,
            created_at=created_at,
            updated_at=updated_at,
            environment_version_id=environment_version_id,
            parent_task_id=parent_task_id,
            parent_run_id=parent_run_id,
            delegation_id=delegation_id,
            delegation_depth=delegation_depth,
            policy_scope_id=policy_scope_id,
            model_config=model_config,
            participants=participants,
            conversation_id=conversation_id,
            workspace_agent_binding_id=workspace_agent_binding_id,
            result_contract=result_contract,
            approval_mode=approval_mode,
            goal_id=goal_id,
            execution_input=execution_input,
            progress=progress,
            input_artifact_ids=input_artifact_ids,
            worktree_id=worktree_id,
            statistics=statistics,
            repository_checkouts=repository_checkouts,
            repository_change_sets=repository_change_sets,
            initiator=initiator,
            input_summary=input_summary,
            inference_only=inference_only,
            handoff_required=handoff_required,
            input_requests_used=input_requests_used,
            skill_invocations=skill_invocations,
            work_contract=work_contract,
            work_contract_outcome=work_contract_outcome,
            platform_operation=platform_operation,
            cost_budget_microunits=cost_budget_microunits,
            cost_budget_currency=cost_budget_currency,
            conversation_mode=conversation_mode,
            source_conversation_id=source_conversation_id,
            build_project_id=build_project_id,
        )

        task.additional_properties = d
        return task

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
