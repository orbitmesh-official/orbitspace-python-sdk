from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.goal_acceptance_contract import GoalAcceptanceContract
    from ..models.goal_deployment_target import GoalDeploymentTarget
    from ..models.goal_maintenance_policy import GoalMaintenancePolicy
    from ..models.goal_workflow_binding import GoalWorkflowBinding


T = TypeVar("T", bound="Goal")


@_attrs_define
class Goal:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        policy_scope_id (str | Unset):
        workspace_id (str | Unset):
        coordinator_binding_id (str | Unset):
        collaborator_binding_ids (list[str] | Unset):
        evaluator_binding_ids (list[str] | Unset):
        cd_binding_id (str | Unset):
        title (str | Unset):
        objective (str | Unset):
        acceptance_contract (GoalAcceptanceContract | Unset):
        completion_target (str | Unset):
        max_iterations (int | Unset):
        current_iteration (int | Unset):
        status (str | Unset):
        state_version (str | Unset):
        latest_iteration_id (str | Unset):
        failure_code (str | Unset):
        failure_message (str | Unset):
        started_at (datetime.datetime | Unset):
        finished_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        execution_mode (str | Unset):
        workflow_version_id (str | Unset):
        workflow_agent_bindings (list[GoalWorkflowBinding] | Unset):
        workflow_environment_bindings (list[GoalWorkflowBinding] | Unset):
        candidate_step_key (str | Unset):
        conversation_id (str | Unset):
        approval_mode (str | Unset):
        token_budget (str | Unset): Zero budgets are unbounded. Usage includes every Task owned by this Goal,
             including delegated, Workflow, evaluation and deployment Tasks.
        cost_budget_microunits (str | Unset):
        compute_budget_ms (str | Unset):
        deadline (datetime.datetime | Unset):
        input_token_usage (str | Unset):
        output_token_usage (str | Unset):
        cost_usage_microunits (str | Unset):
        compute_usage_ms (str | Unset):
        next_event_sequence (str | Unset):
        requirements (list[str] | Unset):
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
        created_by (str | Unset): Authenticated caller who admitted the immutable Goal authority.
        cost_budget_currency (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    coordinator_binding_id: str | Unset = UNSET
    collaborator_binding_ids: list[str] | Unset = UNSET
    evaluator_binding_ids: list[str] | Unset = UNSET
    cd_binding_id: str | Unset = UNSET
    title: str | Unset = UNSET
    objective: str | Unset = UNSET
    acceptance_contract: GoalAcceptanceContract | Unset = UNSET
    completion_target: str | Unset = UNSET
    max_iterations: int | Unset = UNSET
    current_iteration: int | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    latest_iteration_id: str | Unset = UNSET
    failure_code: str | Unset = UNSET
    failure_message: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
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
    input_token_usage: str | Unset = UNSET
    output_token_usage: str | Unset = UNSET
    cost_usage_microunits: str | Unset = UNSET
    compute_usage_ms: str | Unset = UNSET
    next_event_sequence: str | Unset = UNSET
    requirements: list[str] | Unset = UNSET
    deployment_target: GoalDeploymentTarget | Unset = UNSET
    maintenance_policy: GoalMaintenancePolicy | Unset = UNSET
    input_token_budget: str | Unset = UNSET
    output_token_budget: str | Unset = UNSET
    created_by: str | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        policy_scope_id = self.policy_scope_id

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

        current_iteration = self.current_iteration

        status = self.status

        state_version = self.state_version

        latest_iteration_id = self.latest_iteration_id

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

        input_token_usage = self.input_token_usage

        output_token_usage = self.output_token_usage

        cost_usage_microunits = self.cost_usage_microunits

        compute_usage_ms = self.compute_usage_ms

        next_event_sequence = self.next_event_sequence

        requirements: list[str] | Unset = UNSET
        if not isinstance(self.requirements, Unset):
            requirements = self.requirements

        deployment_target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment_target, Unset):
            deployment_target = self.deployment_target.to_dict()

        maintenance_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.maintenance_policy, Unset):
            maintenance_policy = self.maintenance_policy.to_dict()

        input_token_budget = self.input_token_budget

        output_token_budget = self.output_token_budget

        created_by = self.created_by

        cost_budget_currency = self.cost_budget_currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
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
        if current_iteration is not UNSET:
            field_dict["current_iteration"] = current_iteration
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if latest_iteration_id is not UNSET:
            field_dict["latest_iteration_id"] = latest_iteration_id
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
        if input_token_usage is not UNSET:
            field_dict["input_token_usage"] = input_token_usage
        if output_token_usage is not UNSET:
            field_dict["output_token_usage"] = output_token_usage
        if cost_usage_microunits is not UNSET:
            field_dict["cost_usage_microunits"] = cost_usage_microunits
        if compute_usage_ms is not UNSET:
            field_dict["compute_usage_ms"] = compute_usage_ms
        if next_event_sequence is not UNSET:
            field_dict["next_event_sequence"] = next_event_sequence
        if requirements is not UNSET:
            field_dict["requirements"] = requirements
        if deployment_target is not UNSET:
            field_dict["deployment_target"] = deployment_target
        if maintenance_policy is not UNSET:
            field_dict["maintenance_policy"] = maintenance_policy
        if input_token_budget is not UNSET:
            field_dict["input_token_budget"] = input_token_budget
        if output_token_budget is not UNSET:
            field_dict["output_token_budget"] = output_token_budget
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if cost_budget_currency is not UNSET:
            field_dict["cost_budget_currency"] = cost_budget_currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_acceptance_contract import GoalAcceptanceContract
        from ..models.goal_deployment_target import GoalDeploymentTarget
        from ..models.goal_maintenance_policy import GoalMaintenancePolicy
        from ..models.goal_workflow_binding import GoalWorkflowBinding

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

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
        acceptance_contract: GoalAcceptanceContract | Unset
        if isinstance(_acceptance_contract, Unset):
            acceptance_contract = UNSET
        else:
            acceptance_contract = GoalAcceptanceContract.from_dict(_acceptance_contract)

        completion_target = d.pop("completion_target", UNSET)

        max_iterations = d.pop("max_iterations", UNSET)

        current_iteration = d.pop("current_iteration", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        latest_iteration_id = d.pop("latest_iteration_id", UNSET)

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

        input_token_usage = d.pop("input_token_usage", UNSET)

        output_token_usage = d.pop("output_token_usage", UNSET)

        cost_usage_microunits = d.pop("cost_usage_microunits", UNSET)

        compute_usage_ms = d.pop("compute_usage_ms", UNSET)

        next_event_sequence = d.pop("next_event_sequence", UNSET)

        requirements = cast(list[str], d.pop("requirements", UNSET))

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

        created_by = d.pop("created_by", UNSET)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        goal = cls(
            id=id,
            tenant_id=tenant_id,
            policy_scope_id=policy_scope_id,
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
            current_iteration=current_iteration,
            status=status,
            state_version=state_version,
            latest_iteration_id=latest_iteration_id,
            failure_code=failure_code,
            failure_message=failure_message,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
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
            input_token_usage=input_token_usage,
            output_token_usage=output_token_usage,
            cost_usage_microunits=cost_usage_microunits,
            compute_usage_ms=compute_usage_ms,
            next_event_sequence=next_event_sequence,
            requirements=requirements,
            deployment_target=deployment_target,
            maintenance_policy=maintenance_policy,
            input_token_budget=input_token_budget,
            output_token_budget=output_token_budget,
            created_by=created_by,
            cost_budget_currency=cost_budget_currency,
        )

        goal.additional_properties = d
        return goal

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
