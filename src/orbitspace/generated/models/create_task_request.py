from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_task_request_result_contract import (
        CreateTaskRequestResultContract,
    )
    from ..models.model_invocation_config import ModelInvocationConfig
    from ..models.task_input_attachment import TaskInputAttachment
    from ..models.task_participant import TaskParticipant
    from ..models.work_contract import WorkContract


T = TypeVar("T", bound="CreateTaskRequest")


@_attrs_define
class CreateTaskRequest:
    """
    Attributes:
        agent_version_id (str | Unset):
        workspace_id (str | Unset):
        input_ (str | Unset):
        priority (int | Unset):
        idempotency_key (str | Unset):
        environment_version_id (str | Unset):
        policy_scope_id (str | Unset):
        model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
            and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        participants (list[TaskParticipant] | Unset):
        conversation_id (str | Unset):
        workspace_agent_binding_id (str | Unset): When present, agent_version_id and environment_version_id are resolved
             from this active Workspace team binding.
        result_contract (CreateTaskRequestResultContract | Unset):
        approval_mode (str | Unset):
        input_attachments (list[TaskInputAttachment] | Unset):
        worktree_id (str | Unset): Optional explicit branch. When empty, a Conversation reuses its Worktree;
             otherwise a root Task forks an isolated Worktree from Workspace main.
        token_budget (str | Unset): Optional aggregate limits for this Task's complete Run, across every
             model/tool round. Zero keeps the corresponding dimension unlimited.
        cost_budget_microunits (str | Unset): This monetary envelope includes all retries and delegated descendants.
        compute_budget_ms (str | Unset):
        skill_invocations (list[str] | Unset): Explicit caller invocation of Skills already pinned in the Environment.
             Workers cannot supply this field; no implicit delegation inheritance.
        work_contract (WorkContract | Unset):
        cost_budget_currency (str | Unset): Optional assertion against the accepted charge price currency; never FX.
        conversation_mode (str | Unset): Console conversation category: chat, work or build. Empty for legacy records.
        source_conversation_id (str | Unset): Optional provenance only. Does not import history, permissions or files.
        build_project_id (str | Unset): Root Build conversation shared by the project's independent threads.
    """

    agent_version_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    input_: str | Unset = UNSET
    priority: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    participants: list[TaskParticipant] | Unset = UNSET
    conversation_id: str | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    result_contract: CreateTaskRequestResultContract | Unset = UNSET
    approval_mode: str | Unset = UNSET
    input_attachments: list[TaskInputAttachment] | Unset = UNSET
    worktree_id: str | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    skill_invocations: list[str] | Unset = UNSET
    work_contract: WorkContract | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    conversation_mode: str | Unset = UNSET
    source_conversation_id: str | Unset = UNSET
    build_project_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_version_id = self.agent_version_id

        workspace_id = self.workspace_id

        input_ = self.input_

        priority = self.priority

        idempotency_key = self.idempotency_key

        environment_version_id = self.environment_version_id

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

        input_attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.input_attachments, Unset):
            input_attachments = []
            for input_attachments_item_data in self.input_attachments:
                input_attachments_item = input_attachments_item_data.to_dict()
                input_attachments.append(input_attachments_item)

        worktree_id = self.worktree_id

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        skill_invocations: list[str] | Unset = UNSET
        if not isinstance(self.skill_invocations, Unset):
            skill_invocations = self.skill_invocations

        work_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work_contract, Unset):
            work_contract = self.work_contract.to_dict()

        cost_budget_currency = self.cost_budget_currency

        conversation_mode = self.conversation_mode

        source_conversation_id = self.source_conversation_id

        build_project_id = self.build_project_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if input_ is not UNSET:
            field_dict["input"] = input_
        if priority is not UNSET:
            field_dict["priority"] = priority
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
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
        if input_attachments is not UNSET:
            field_dict["input_attachments"] = input_attachments
        if worktree_id is not UNSET:
            field_dict["worktree_id"] = worktree_id
        if token_budget is not UNSET:
            field_dict["token_budget"] = token_budget
        if cost_budget_microunits is not UNSET:
            field_dict["cost_budget_microunits"] = cost_budget_microunits
        if compute_budget_ms is not UNSET:
            field_dict["compute_budget_ms"] = compute_budget_ms
        if skill_invocations is not UNSET:
            field_dict["skill_invocations"] = skill_invocations
        if work_contract is not UNSET:
            field_dict["work_contract"] = work_contract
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
        from ..models.create_task_request_result_contract import (
            CreateTaskRequestResultContract,
        )
        from ..models.model_invocation_config import ModelInvocationConfig
        from ..models.task_input_attachment import TaskInputAttachment
        from ..models.task_participant import TaskParticipant
        from ..models.work_contract import WorkContract

        d = dict(src_dict)
        agent_version_id = d.pop("agent_version_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        input_ = d.pop("input", UNSET)

        priority = d.pop("priority", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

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
        result_contract: CreateTaskRequestResultContract | Unset
        if isinstance(_result_contract, Unset):
            result_contract = UNSET
        else:
            result_contract = CreateTaskRequestResultContract.from_dict(
                _result_contract
            )

        approval_mode = d.pop("approval_mode", UNSET)

        _input_attachments = d.pop("input_attachments", UNSET)
        input_attachments: list[TaskInputAttachment] | Unset = UNSET
        if _input_attachments is not UNSET:
            input_attachments = []
            for input_attachments_item_data in _input_attachments:
                input_attachments_item = TaskInputAttachment.from_dict(
                    input_attachments_item_data
                )

                input_attachments.append(input_attachments_item)

        worktree_id = d.pop("worktree_id", UNSET)

        token_budget = d.pop("token_budget", UNSET)

        cost_budget_microunits = d.pop("cost_budget_microunits", UNSET)

        compute_budget_ms = d.pop("compute_budget_ms", UNSET)

        skill_invocations = cast(list[str], d.pop("skill_invocations", UNSET))

        _work_contract = d.pop("work_contract", UNSET)
        work_contract: WorkContract | Unset
        if isinstance(_work_contract, Unset):
            work_contract = UNSET
        else:
            work_contract = WorkContract.from_dict(_work_contract)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        conversation_mode = d.pop("conversation_mode", UNSET)

        source_conversation_id = d.pop("source_conversation_id", UNSET)

        build_project_id = d.pop("build_project_id", UNSET)

        create_task_request = cls(
            agent_version_id=agent_version_id,
            workspace_id=workspace_id,
            input_=input_,
            priority=priority,
            idempotency_key=idempotency_key,
            environment_version_id=environment_version_id,
            policy_scope_id=policy_scope_id,
            model_config=model_config,
            participants=participants,
            conversation_id=conversation_id,
            workspace_agent_binding_id=workspace_agent_binding_id,
            result_contract=result_contract,
            approval_mode=approval_mode,
            input_attachments=input_attachments,
            worktree_id=worktree_id,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            skill_invocations=skill_invocations,
            work_contract=work_contract,
            cost_budget_currency=cost_budget_currency,
            conversation_mode=conversation_mode,
            source_conversation_id=source_conversation_id,
            build_project_id=build_project_id,
        )

        create_task_request.additional_properties = d
        return create_task_request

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
