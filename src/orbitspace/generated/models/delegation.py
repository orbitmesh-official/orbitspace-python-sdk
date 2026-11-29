from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delegation_handoff import DelegationHandoff
    from ..models.delegation_result_contract import DelegationResultContract
    from ..models.model_invocation_config import ModelInvocationConfig


T = TypeVar("T", bound="Delegation")


@_attrs_define
class Delegation:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        parent_task_id (str | Unset):
        parent_run_id (str | Unset):
        child_task_id (str | Unset):
        child_agent_version_id (str | Unset):
        child_environment_version_id (str | Unset):
        child_workspace_id (str | Unset):
        input_ (str | Unset):
        context_refs (list[str] | Unset):
        input_artifact_ids (list[str] | Unset):
        result_contract (DelegationResultContract | Unset):
        deadline (datetime.datetime | Unset):
        token_budget (str | Unset):
        cost_budget_microunits (str | Unset):
        compute_budget_ms (str | Unset):
        depth (int | Unset):
        max_depth (int | Unset):
        cancellation_policy (str | Unset):
        approval_policy (str | Unset):
        child_task_status (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        child_run_id (str | Unset):
        child_run_status (str | Unset):
        child_final_output (str | Unset):
        child_failure_code (str | Unset):
        child_failure_message (str | Unset):
        wait_for_completion (bool | Unset):
        input_token_usage (str | Unset):
        output_token_usage (str | Unset):
        cost_usage_microunits (str | Unset):
        compute_usage_ms (str | Unset):
        budget_exhausted (bool | Unset):
        budget_exhausted_dimension (str | Unset):
        budget_exhausted_at (datetime.datetime | Unset):
        token_usage (str | Unset):
        join_id (str | Unset):
        result_artifact_ids (list[str] | Unset):
        model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
            and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        child_workspace_agent_binding_id (str | Unset):
        workspace_delegation_grant_id (str | Unset):
        workspace_delegation_grant_state_version (str | Unset):
        handoff (DelegationHandoff | Unset): Optional immutable, domain-neutral orbitspace.handoff/v1 envelope.
        cost_budget_currency (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    parent_task_id: str | Unset = UNSET
    parent_run_id: str | Unset = UNSET
    child_task_id: str | Unset = UNSET
    child_agent_version_id: str | Unset = UNSET
    child_environment_version_id: str | Unset = UNSET
    child_workspace_id: str | Unset = UNSET
    input_: str | Unset = UNSET
    context_refs: list[str] | Unset = UNSET
    input_artifact_ids: list[str] | Unset = UNSET
    result_contract: DelegationResultContract | Unset = UNSET
    deadline: datetime.datetime | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    depth: int | Unset = UNSET
    max_depth: int | Unset = UNSET
    cancellation_policy: str | Unset = UNSET
    approval_policy: str | Unset = UNSET
    child_task_status: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    child_run_id: str | Unset = UNSET
    child_run_status: str | Unset = UNSET
    child_final_output: str | Unset = UNSET
    child_failure_code: str | Unset = UNSET
    child_failure_message: str | Unset = UNSET
    wait_for_completion: bool | Unset = UNSET
    input_token_usage: str | Unset = UNSET
    output_token_usage: str | Unset = UNSET
    cost_usage_microunits: str | Unset = UNSET
    compute_usage_ms: str | Unset = UNSET
    budget_exhausted: bool | Unset = UNSET
    budget_exhausted_dimension: str | Unset = UNSET
    budget_exhausted_at: datetime.datetime | Unset = UNSET
    token_usage: str | Unset = UNSET
    join_id: str | Unset = UNSET
    result_artifact_ids: list[str] | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    child_workspace_agent_binding_id: str | Unset = UNSET
    workspace_delegation_grant_id: str | Unset = UNSET
    workspace_delegation_grant_state_version: str | Unset = UNSET
    handoff: DelegationHandoff | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        parent_task_id = self.parent_task_id

        parent_run_id = self.parent_run_id

        child_task_id = self.child_task_id

        child_agent_version_id = self.child_agent_version_id

        child_environment_version_id = self.child_environment_version_id

        child_workspace_id = self.child_workspace_id

        input_ = self.input_

        context_refs: list[str] | Unset = UNSET
        if not isinstance(self.context_refs, Unset):
            context_refs = self.context_refs

        input_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.input_artifact_ids, Unset):
            input_artifact_ids = self.input_artifact_ids

        result_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result_contract, Unset):
            result_contract = self.result_contract.to_dict()

        deadline: str | Unset = UNSET
        if not isinstance(self.deadline, Unset):
            deadline = self.deadline.isoformat()

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        depth = self.depth

        max_depth = self.max_depth

        cancellation_policy = self.cancellation_policy

        approval_policy = self.approval_policy

        child_task_status = self.child_task_status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        child_run_id = self.child_run_id

        child_run_status = self.child_run_status

        child_final_output = self.child_final_output

        child_failure_code = self.child_failure_code

        child_failure_message = self.child_failure_message

        wait_for_completion = self.wait_for_completion

        input_token_usage = self.input_token_usage

        output_token_usage = self.output_token_usage

        cost_usage_microunits = self.cost_usage_microunits

        compute_usage_ms = self.compute_usage_ms

        budget_exhausted = self.budget_exhausted

        budget_exhausted_dimension = self.budget_exhausted_dimension

        budget_exhausted_at: str | Unset = UNSET
        if not isinstance(self.budget_exhausted_at, Unset):
            budget_exhausted_at = self.budget_exhausted_at.isoformat()

        token_usage = self.token_usage

        join_id = self.join_id

        result_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.result_artifact_ids, Unset):
            result_artifact_ids = self.result_artifact_ids

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        child_workspace_agent_binding_id = self.child_workspace_agent_binding_id

        workspace_delegation_grant_id = self.workspace_delegation_grant_id

        workspace_delegation_grant_state_version = (
            self.workspace_delegation_grant_state_version
        )

        handoff: dict[str, Any] | Unset = UNSET
        if not isinstance(self.handoff, Unset):
            handoff = self.handoff.to_dict()

        cost_budget_currency = self.cost_budget_currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if parent_task_id is not UNSET:
            field_dict["parent_task_id"] = parent_task_id
        if parent_run_id is not UNSET:
            field_dict["parent_run_id"] = parent_run_id
        if child_task_id is not UNSET:
            field_dict["child_task_id"] = child_task_id
        if child_agent_version_id is not UNSET:
            field_dict["child_agent_version_id"] = child_agent_version_id
        if child_environment_version_id is not UNSET:
            field_dict["child_environment_version_id"] = child_environment_version_id
        if child_workspace_id is not UNSET:
            field_dict["child_workspace_id"] = child_workspace_id
        if input_ is not UNSET:
            field_dict["input"] = input_
        if context_refs is not UNSET:
            field_dict["context_refs"] = context_refs
        if input_artifact_ids is not UNSET:
            field_dict["input_artifact_ids"] = input_artifact_ids
        if result_contract is not UNSET:
            field_dict["result_contract"] = result_contract
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if token_budget is not UNSET:
            field_dict["token_budget"] = token_budget
        if cost_budget_microunits is not UNSET:
            field_dict["cost_budget_microunits"] = cost_budget_microunits
        if compute_budget_ms is not UNSET:
            field_dict["compute_budget_ms"] = compute_budget_ms
        if depth is not UNSET:
            field_dict["depth"] = depth
        if max_depth is not UNSET:
            field_dict["max_depth"] = max_depth
        if cancellation_policy is not UNSET:
            field_dict["cancellation_policy"] = cancellation_policy
        if approval_policy is not UNSET:
            field_dict["approval_policy"] = approval_policy
        if child_task_status is not UNSET:
            field_dict["child_task_status"] = child_task_status
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if child_run_id is not UNSET:
            field_dict["child_run_id"] = child_run_id
        if child_run_status is not UNSET:
            field_dict["child_run_status"] = child_run_status
        if child_final_output is not UNSET:
            field_dict["child_final_output"] = child_final_output
        if child_failure_code is not UNSET:
            field_dict["child_failure_code"] = child_failure_code
        if child_failure_message is not UNSET:
            field_dict["child_failure_message"] = child_failure_message
        if wait_for_completion is not UNSET:
            field_dict["wait_for_completion"] = wait_for_completion
        if input_token_usage is not UNSET:
            field_dict["input_token_usage"] = input_token_usage
        if output_token_usage is not UNSET:
            field_dict["output_token_usage"] = output_token_usage
        if cost_usage_microunits is not UNSET:
            field_dict["cost_usage_microunits"] = cost_usage_microunits
        if compute_usage_ms is not UNSET:
            field_dict["compute_usage_ms"] = compute_usage_ms
        if budget_exhausted is not UNSET:
            field_dict["budget_exhausted"] = budget_exhausted
        if budget_exhausted_dimension is not UNSET:
            field_dict["budget_exhausted_dimension"] = budget_exhausted_dimension
        if budget_exhausted_at is not UNSET:
            field_dict["budget_exhausted_at"] = budget_exhausted_at
        if token_usage is not UNSET:
            field_dict["token_usage"] = token_usage
        if join_id is not UNSET:
            field_dict["join_id"] = join_id
        if result_artifact_ids is not UNSET:
            field_dict["result_artifact_ids"] = result_artifact_ids
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if child_workspace_agent_binding_id is not UNSET:
            field_dict["child_workspace_agent_binding_id"] = (
                child_workspace_agent_binding_id
            )
        if workspace_delegation_grant_id is not UNSET:
            field_dict["workspace_delegation_grant_id"] = workspace_delegation_grant_id
        if workspace_delegation_grant_state_version is not UNSET:
            field_dict["workspace_delegation_grant_state_version"] = (
                workspace_delegation_grant_state_version
            )
        if handoff is not UNSET:
            field_dict["handoff"] = handoff
        if cost_budget_currency is not UNSET:
            field_dict["cost_budget_currency"] = cost_budget_currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delegation_handoff import DelegationHandoff
        from ..models.delegation_result_contract import DelegationResultContract
        from ..models.model_invocation_config import ModelInvocationConfig

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        parent_task_id = d.pop("parent_task_id", UNSET)

        parent_run_id = d.pop("parent_run_id", UNSET)

        child_task_id = d.pop("child_task_id", UNSET)

        child_agent_version_id = d.pop("child_agent_version_id", UNSET)

        child_environment_version_id = d.pop("child_environment_version_id", UNSET)

        child_workspace_id = d.pop("child_workspace_id", UNSET)

        input_ = d.pop("input", UNSET)

        context_refs = cast(list[str], d.pop("context_refs", UNSET))

        input_artifact_ids = cast(list[str], d.pop("input_artifact_ids", UNSET))

        _result_contract = d.pop("result_contract", UNSET)
        result_contract: DelegationResultContract | Unset
        if isinstance(_result_contract, Unset):
            result_contract = UNSET
        else:
            result_contract = DelegationResultContract.from_dict(_result_contract)

        _deadline = d.pop("deadline", UNSET)
        deadline: datetime.datetime | Unset
        if isinstance(_deadline, Unset):
            deadline = UNSET
        else:
            deadline = isoparse(_deadline)

        token_budget = d.pop("token_budget", UNSET)

        cost_budget_microunits = d.pop("cost_budget_microunits", UNSET)

        compute_budget_ms = d.pop("compute_budget_ms", UNSET)

        depth = d.pop("depth", UNSET)

        max_depth = d.pop("max_depth", UNSET)

        cancellation_policy = d.pop("cancellation_policy", UNSET)

        approval_policy = d.pop("approval_policy", UNSET)

        child_task_status = d.pop("child_task_status", UNSET)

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

        child_run_id = d.pop("child_run_id", UNSET)

        child_run_status = d.pop("child_run_status", UNSET)

        child_final_output = d.pop("child_final_output", UNSET)

        child_failure_code = d.pop("child_failure_code", UNSET)

        child_failure_message = d.pop("child_failure_message", UNSET)

        wait_for_completion = d.pop("wait_for_completion", UNSET)

        input_token_usage = d.pop("input_token_usage", UNSET)

        output_token_usage = d.pop("output_token_usage", UNSET)

        cost_usage_microunits = d.pop("cost_usage_microunits", UNSET)

        compute_usage_ms = d.pop("compute_usage_ms", UNSET)

        budget_exhausted = d.pop("budget_exhausted", UNSET)

        budget_exhausted_dimension = d.pop("budget_exhausted_dimension", UNSET)

        _budget_exhausted_at = d.pop("budget_exhausted_at", UNSET)
        budget_exhausted_at: datetime.datetime | Unset
        if isinstance(_budget_exhausted_at, Unset):
            budget_exhausted_at = UNSET
        else:
            budget_exhausted_at = isoparse(_budget_exhausted_at)

        token_usage = d.pop("token_usage", UNSET)

        join_id = d.pop("join_id", UNSET)

        result_artifact_ids = cast(list[str], d.pop("result_artifact_ids", UNSET))

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        child_workspace_agent_binding_id = d.pop(
            "child_workspace_agent_binding_id", UNSET
        )

        workspace_delegation_grant_id = d.pop("workspace_delegation_grant_id", UNSET)

        workspace_delegation_grant_state_version = d.pop(
            "workspace_delegation_grant_state_version", UNSET
        )

        _handoff = d.pop("handoff", UNSET)
        handoff: DelegationHandoff | Unset
        if isinstance(_handoff, Unset):
            handoff = UNSET
        else:
            handoff = DelegationHandoff.from_dict(_handoff)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        delegation = cls(
            id=id,
            tenant_id=tenant_id,
            parent_task_id=parent_task_id,
            parent_run_id=parent_run_id,
            child_task_id=child_task_id,
            child_agent_version_id=child_agent_version_id,
            child_environment_version_id=child_environment_version_id,
            child_workspace_id=child_workspace_id,
            input_=input_,
            context_refs=context_refs,
            input_artifact_ids=input_artifact_ids,
            result_contract=result_contract,
            deadline=deadline,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            depth=depth,
            max_depth=max_depth,
            cancellation_policy=cancellation_policy,
            approval_policy=approval_policy,
            child_task_status=child_task_status,
            created_at=created_at,
            updated_at=updated_at,
            child_run_id=child_run_id,
            child_run_status=child_run_status,
            child_final_output=child_final_output,
            child_failure_code=child_failure_code,
            child_failure_message=child_failure_message,
            wait_for_completion=wait_for_completion,
            input_token_usage=input_token_usage,
            output_token_usage=output_token_usage,
            cost_usage_microunits=cost_usage_microunits,
            compute_usage_ms=compute_usage_ms,
            budget_exhausted=budget_exhausted,
            budget_exhausted_dimension=budget_exhausted_dimension,
            budget_exhausted_at=budget_exhausted_at,
            token_usage=token_usage,
            join_id=join_id,
            result_artifact_ids=result_artifact_ids,
            model_config=model_config,
            child_workspace_agent_binding_id=child_workspace_agent_binding_id,
            workspace_delegation_grant_id=workspace_delegation_grant_id,
            workspace_delegation_grant_state_version=workspace_delegation_grant_state_version,
            handoff=handoff,
            cost_budget_currency=cost_budget_currency,
        )

        delegation.additional_properties = d
        return delegation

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
