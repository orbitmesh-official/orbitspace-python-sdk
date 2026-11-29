from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_goal_request_acceptance_contract import (
        CreateGoalRequestAcceptanceContract,
    )
    from ..models.goal_deployment_target import GoalDeploymentTarget
    from ..models.goal_maintenance_policy import GoalMaintenancePolicy
    from ..models.goal_workflow_binding import GoalWorkflowBinding


T = TypeVar("T", bound="CreateGoalRequest")


@_attrs_define
class CreateGoalRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        coordinator_binding_id (str | Unset):
        collaborator_binding_ids (list[str] | Unset):
        evaluator_binding_ids (list[str] | Unset):
        cd_binding_id (str | Unset):
        title (str | Unset):
        objective (str | Unset):
        acceptance_contract (CreateGoalRequestAcceptanceContract | Unset): Candidate acceptance schema. Independent
            Review and CD outcomes are
             enforced by completion_target after this schema passes.
        completion_target (str | Unset):
        max_iterations (int | Unset):
        idempotency_key (str | Unset):
        execution_mode (str | Unset):
        workflow_version_id (str | Unset):
        workflow_agent_bindings (list[GoalWorkflowBinding] | Unset):
        workflow_environment_bindings (list[GoalWorkflowBinding] | Unset):
        candidate_step_key (str | Unset):
        conversation_id (str | Unset):
        approval_mode (str | Unset):
        token_budget (str | Unset): Zero means unbounded.
        cost_budget_microunits (str | Unset):
        compute_budget_ms (str | Unset):
        deadline (datetime.datetime | Unset):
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
        cost_budget_currency (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    coordinator_binding_id: str | Unset = UNSET
    collaborator_binding_ids: list[str] | Unset = UNSET
    evaluator_binding_ids: list[str] | Unset = UNSET
    cd_binding_id: str | Unset = UNSET
    title: str | Unset = UNSET
    objective: str | Unset = UNSET
    acceptance_contract: CreateGoalRequestAcceptanceContract | Unset = UNSET
    completion_target: str | Unset = UNSET
    max_iterations: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    execution_mode: str | Unset = UNSET
    workflow_version_id: str | Unset = UNSET
    workflow_agent_bindings: list[GoalWorkflowBinding] | Unset = UNSET
    workflow_environment_bindings: list[GoalWorkflowBinding] | Unset = UNSET
    candidate_step_key: str | Unset = UNSET
    conversation_id: str | Unset = UNSET
    approval_mode: str | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    deadline: datetime.datetime | Unset = UNSET
    deployment_target: GoalDeploymentTarget | Unset = UNSET
    maintenance_policy: GoalMaintenancePolicy | Unset = UNSET
    input_token_budget: str | Unset = UNSET
    output_token_budget: str | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        coordinator_binding_id = self.coordinator_binding_id

        collaborator_binding_ids: list[str] | Unset = UNSET
        if not isinstance(self.collaborator_binding_ids, Unset):
            collaborator_binding_ids = self.collaborator_binding_ids

        evaluator_binding_ids: list[str] | Unset = UNSET
        if not isinstance(self.evaluator_binding_ids, Unset):
            evaluator_binding_ids = self.evaluator_binding_ids

        cd_binding_id = self.cd_binding_id

        title = self.title

        objective = self.objective

        acceptance_contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acceptance_contract, Unset):
            acceptance_contract = self.acceptance_contract.to_dict()

        completion_target = self.completion_target

        max_iterations = self.max_iterations

        idempotency_key = self.idempotency_key

        execution_mode = self.execution_mode

        workflow_version_id = self.workflow_version_id

        workflow_agent_bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.workflow_agent_bindings, Unset):
            workflow_agent_bindings = []
            for workflow_agent_bindings_item_data in self.workflow_agent_bindings:
                workflow_agent_bindings_item = (
                    workflow_agent_bindings_item_data.to_dict()
                )
                workflow_agent_bindings.append(workflow_agent_bindings_item)

        workflow_environment_bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.workflow_environment_bindings, Unset):
            workflow_environment_bindings = []
            for (
                workflow_environment_bindings_item_data
            ) in self.workflow_environment_bindings:
                workflow_environment_bindings_item = (
                    workflow_environment_bindings_item_data.to_dict()
                )
                workflow_environment_bindings.append(workflow_environment_bindings_item)

        candidate_step_key = self.candidate_step_key

        conversation_id = self.conversation_id

        approval_mode = self.approval_mode

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        deadline: str | Unset = UNSET
        if not isinstance(self.deadline, Unset):
            deadline = self.deadline.isoformat()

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
        if coordinator_binding_id is not UNSET:
            field_dict["coordinator_binding_id"] = coordinator_binding_id
        if collaborator_binding_ids is not UNSET:
            field_dict["collaborator_binding_ids"] = collaborator_binding_ids
        if evaluator_binding_ids is not UNSET:
            field_dict["evaluator_binding_ids"] = evaluator_binding_ids
        if cd_binding_id is not UNSET:
            field_dict["cd_binding_id"] = cd_binding_id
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
        if execution_mode is not UNSET:
            field_dict["execution_mode"] = execution_mode
        if workflow_version_id is not UNSET:
            field_dict["workflow_version_id"] = workflow_version_id
        if workflow_agent_bindings is not UNSET:
            field_dict["workflow_agent_bindings"] = workflow_agent_bindings
        if workflow_environment_bindings is not UNSET:
            field_dict["workflow_environment_bindings"] = workflow_environment_bindings
        if candidate_step_key is not UNSET:
            field_dict["candidate_step_key"] = candidate_step_key
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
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
        from ..models.create_goal_request_acceptance_contract import (
            CreateGoalRequestAcceptanceContract,
        )
        from ..models.goal_deployment_target import GoalDeploymentTarget
        from ..models.goal_maintenance_policy import GoalMaintenancePolicy
        from ..models.goal_workflow_binding import GoalWorkflowBinding

        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        coordinator_binding_id = d.pop("coordinator_binding_id", UNSET)

        collaborator_binding_ids = cast(
            list[str], d.pop("collaborator_binding_ids", UNSET)
        )

        evaluator_binding_ids = cast(list[str], d.pop("evaluator_binding_ids", UNSET))

        cd_binding_id = d.pop("cd_binding_id", UNSET)

        title = d.pop("title", UNSET)

        objective = d.pop("objective", UNSET)

        _acceptance_contract = d.pop("acceptance_contract", UNSET)
        acceptance_contract: CreateGoalRequestAcceptanceContract | Unset
        if isinstance(_acceptance_contract, Unset):
            acceptance_contract = UNSET
        else:
            acceptance_contract = CreateGoalRequestAcceptanceContract.from_dict(
                _acceptance_contract
            )

        completion_target = d.pop("completion_target", UNSET)

        max_iterations = d.pop("max_iterations", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        execution_mode = d.pop("execution_mode", UNSET)

        workflow_version_id = d.pop("workflow_version_id", UNSET)

        _workflow_agent_bindings = d.pop("workflow_agent_bindings", UNSET)
        workflow_agent_bindings: list[GoalWorkflowBinding] | Unset = UNSET
        if _workflow_agent_bindings is not UNSET:
            workflow_agent_bindings = []
            for workflow_agent_bindings_item_data in _workflow_agent_bindings:
                workflow_agent_bindings_item = GoalWorkflowBinding.from_dict(
                    workflow_agent_bindings_item_data
                )

                workflow_agent_bindings.append(workflow_agent_bindings_item)

        _workflow_environment_bindings = d.pop("workflow_environment_bindings", UNSET)
        workflow_environment_bindings: list[GoalWorkflowBinding] | Unset = UNSET
        if _workflow_environment_bindings is not UNSET:
            workflow_environment_bindings = []
            for (
                workflow_environment_bindings_item_data
            ) in _workflow_environment_bindings:
                workflow_environment_bindings_item = GoalWorkflowBinding.from_dict(
                    workflow_environment_bindings_item_data
                )

                workflow_environment_bindings.append(workflow_environment_bindings_item)

        candidate_step_key = d.pop("candidate_step_key", UNSET)

        conversation_id = d.pop("conversation_id", UNSET)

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

        create_goal_request = cls(
            workspace_id=workspace_id,
            coordinator_binding_id=coordinator_binding_id,
            collaborator_binding_ids=collaborator_binding_ids,
            evaluator_binding_ids=evaluator_binding_ids,
            cd_binding_id=cd_binding_id,
            title=title,
            objective=objective,
            acceptance_contract=acceptance_contract,
            completion_target=completion_target,
            max_iterations=max_iterations,
            idempotency_key=idempotency_key,
            execution_mode=execution_mode,
            workflow_version_id=workflow_version_id,
            workflow_agent_bindings=workflow_agent_bindings,
            workflow_environment_bindings=workflow_environment_bindings,
            candidate_step_key=candidate_step_key,
            conversation_id=conversation_id,
            approval_mode=approval_mode,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            deadline=deadline,
            deployment_target=deployment_target,
            maintenance_policy=maintenance_policy,
            input_token_budget=input_token_budget,
            output_token_budget=output_token_budget,
            cost_budget_currency=cost_budget_currency,
        )

        create_goal_request.additional_properties = d
        return create_goal_request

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
