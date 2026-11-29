from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_goal_experience_request_acceptance_contract import (
        CreateGoalExperienceRequestAcceptanceContract,
    )
    from ..models.goal_deployment_target import GoalDeploymentTarget
    from ..models.goal_maintenance_policy import GoalMaintenancePolicy


T = TypeVar("T", bound="CreateGoalExperienceRequest")


@_attrs_define
class CreateGoalExperienceRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        title (str | Unset):
        objective (str | Unset):
        acceptance_contract (CreateGoalExperienceRequestAcceptanceContract | Unset): Candidate acceptance schema. It is
            evaluated before independent Review
             and CD. Review and release outcomes are selected with completion_target
             and cannot be self-asserted by the candidate manifest.
        completion_target (str | Unset):
        max_iterations (int | Unset):
        idempotency_key (str | Unset):
        approval_mode (str | Unset):
        token_budget (str | Unset):
        cost_budget_microunits (str | Unset):
        compute_budget_ms (str | Unset):
        deadline (datetime.datetime | Unset):
        start_immediately (bool | Unset):
        workflow_reference (str | Unset): Optional immutable Workflow Registry reference, for example
             workflow://orbitspace/software-delivery@1.6.6. When set, OrbitSpace
             resolves every Workflow agent and environment binding by the matching
             active Workspace Agent slot key. When omitted, the Goal runs in adaptive
             coordination mode.
        candidate_step_key (str | Unset): Required with workflow_reference. Names the Workflow step whose result is
             the immutable candidate evaluated by the Goal lifecycle.
        deployment_target (GoalDeploymentTarget | Unset): Immutable production destination and optimistic concurrency
            precondition.
             An empty expected_current_release_id means a first deployment; it must not
             replace an existing instance. Omission of this message preserves legacy Goals.
        maintenance_policy (GoalMaintenancePolicy | Unset): Immutable authorization envelope for a governed maintenance
            Goal. This
             narrows existing tenant, Workspace, Environment and Tool authorization; it
             never grants new authority.
        input_token_budget (str | Unset): Independent hard ceilings across every Goal Task; zero is unbounded.
             These intersect the combined token_budget and receive no terminal grace.
        output_token_budget (str | Unset):
        cost_budget_currency (str | Unset): Optional assertion. The accepted charge quote fixes the monetary unit.
    """

    workspace_id: str | Unset = UNSET
    title: str | Unset = UNSET
    objective: str | Unset = UNSET
    acceptance_contract: CreateGoalExperienceRequestAcceptanceContract | Unset = UNSET
    completion_target: str | Unset = UNSET
    max_iterations: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    approval_mode: str | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    deadline: datetime.datetime | Unset = UNSET
    start_immediately: bool | Unset = UNSET
    workflow_reference: str | Unset = UNSET
    candidate_step_key: str | Unset = UNSET
    deployment_target: GoalDeploymentTarget | Unset = UNSET
    maintenance_policy: GoalMaintenancePolicy | Unset = UNSET
    input_token_budget: str | Unset = UNSET
    output_token_budget: str | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        title = self.title

        objective = self.objective

        acceptance_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acceptance_contract, Unset):
            acceptance_contract = self.acceptance_contract.to_dict()

        completion_target = self.completion_target

        max_iterations = self.max_iterations

        idempotency_key = self.idempotency_key

        approval_mode = self.approval_mode

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        deadline: str | Unset = UNSET
        if not isinstance(self.deadline, Unset):
            deadline = self.deadline.isoformat()

        start_immediately = self.start_immediately

        workflow_reference = self.workflow_reference

        candidate_step_key = self.candidate_step_key

        deployment_target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment_target, Unset):
            deployment_target = self.deployment_target.to_dict()

        maintenance_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.maintenance_policy, Unset):
            maintenance_policy = self.maintenance_policy.to_dict()

        input_token_budget = self.input_token_budget

        output_token_budget = self.output_token_budget

        cost_budget_currency = self.cost_budget_currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if title is not UNSET:
            field_dict["title"] = title
        if objective is not UNSET:
            field_dict["objective"] = objective
        if acceptance_contract is not UNSET:
            field_dict["acceptance_contract"] = acceptance_contract
        if completion_target is not UNSET:
            field_dict["completion_target"] = completion_target
        if max_iterations is not UNSET:
            field_dict["max_iterations"] = max_iterations
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if approval_mode is not UNSET:
            field_dict["approval_mode"] = approval_mode
        if token_budget is not UNSET:
            field_dict["token_budget"] = token_budget
        if cost_budget_microunits is not UNSET:
            field_dict["cost_budget_microunits"] = cost_budget_microunits
        if compute_budget_ms is not UNSET:
            field_dict["compute_budget_ms"] = compute_budget_ms
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if start_immediately is not UNSET:
            field_dict["start_immediately"] = start_immediately
        if workflow_reference is not UNSET:
            field_dict["workflow_reference"] = workflow_reference
        if candidate_step_key is not UNSET:
            field_dict["candidate_step_key"] = candidate_step_key
        if deployment_target is not UNSET:
            field_dict["deployment_target"] = deployment_target
        if maintenance_policy is not UNSET:
            field_dict["maintenance_policy"] = maintenance_policy
        if input_token_budget is not UNSET:
            field_dict["input_token_budget"] = input_token_budget
        if output_token_budget is not UNSET:
            field_dict["output_token_budget"] = output_token_budget
        if cost_budget_currency is not UNSET:
            field_dict["cost_budget_currency"] = cost_budget_currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_goal_experience_request_acceptance_contract import (
            CreateGoalExperienceRequestAcceptanceContract,
        )
        from ..models.goal_deployment_target import GoalDeploymentTarget
        from ..models.goal_maintenance_policy import GoalMaintenancePolicy

        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        title = d.pop("title", UNSET)

        objective = d.pop("objective", UNSET)

        _acceptance_contract = d.pop("acceptance_contract", UNSET)
        acceptance_contract: CreateGoalExperienceRequestAcceptanceContract | Unset
        if isinstance(_acceptance_contract, Unset):
            acceptance_contract = UNSET
        else:
            acceptance_contract = (
                CreateGoalExperienceRequestAcceptanceContract.from_dict(
                    _acceptance_contract
                )
            )

        completion_target = d.pop("completion_target", UNSET)

        max_iterations = d.pop("max_iterations", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        approval_mode = d.pop("approval_mode", UNSET)

        token_budget = d.pop("token_budget", UNSET)

        cost_budget_microunits = d.pop("cost_budget_microunits", UNSET)

        compute_budget_ms = d.pop("compute_budget_ms", UNSET)

        _deadline = d.pop("deadline", UNSET)
        deadline: datetime.datetime | Unset
        if isinstance(_deadline, Unset):
            deadline = UNSET
        else:
            deadline = isoparse(_deadline)

        start_immediately = d.pop("start_immediately", UNSET)

        workflow_reference = d.pop("workflow_reference", UNSET)

        candidate_step_key = d.pop("candidate_step_key", UNSET)

        _deployment_target = d.pop("deployment_target", UNSET)
        deployment_target: GoalDeploymentTarget | Unset
        if isinstance(_deployment_target, Unset):
            deployment_target = UNSET
        else:
            deployment_target = GoalDeploymentTarget.from_dict(_deployment_target)

        _maintenance_policy = d.pop("maintenance_policy", UNSET)
        maintenance_policy: GoalMaintenancePolicy | Unset
        if isinstance(_maintenance_policy, Unset):
            maintenance_policy = UNSET
        else:
            maintenance_policy = GoalMaintenancePolicy.from_dict(_maintenance_policy)

        input_token_budget = d.pop("input_token_budget", UNSET)

        output_token_budget = d.pop("output_token_budget", UNSET)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        create_goal_experience_request = cls(
            workspace_id=workspace_id,
            title=title,
            objective=objective,
            acceptance_contract=acceptance_contract,
            completion_target=completion_target,
            max_iterations=max_iterations,
            idempotency_key=idempotency_key,
            approval_mode=approval_mode,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            deadline=deadline,
            start_immediately=start_immediately,
            workflow_reference=workflow_reference,
            candidate_step_key=candidate_step_key,
            deployment_target=deployment_target,
            maintenance_policy=maintenance_policy,
            input_token_budget=input_token_budget,
            output_token_budget=output_token_budget,
            cost_budget_currency=cost_budget_currency,
        )

        create_goal_experience_request.additional_properties = d
        return create_goal_experience_request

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
