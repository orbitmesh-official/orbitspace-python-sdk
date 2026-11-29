from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow_binding import WorkflowBinding


T = TypeVar("T", bound="CreateWorkflowExecutionRequest")


@_attrs_define
class CreateWorkflowExecutionRequest:
    """
    Attributes:
        registry_version_id (str | Unset):
        workspace_id (str | Unset):
        input_ (str | Unset):
        priority (int | Unset):
        idempotency_key (str | Unset):
        agent_bindings (list[WorkflowBinding] | Unset):
        environment_bindings (list[WorkflowBinding] | Unset):
        policy_scope_id (str | Unset):
        approval_mode (str | Unset):
    """

    registry_version_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    input_: str | Unset = UNSET
    priority: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    agent_bindings: list[WorkflowBinding] | Unset = UNSET
    environment_bindings: list[WorkflowBinding] | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    approval_mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_version_id = self.registry_version_id

        workspace_id = self.workspace_id

        input_ = self.input_

        priority = self.priority

        idempotency_key = self.idempotency_key

        agent_bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.agent_bindings, Unset):
            agent_bindings = []
            for agent_bindings_item_data in self.agent_bindings:
                agent_bindings_item = agent_bindings_item_data.to_dict()
                agent_bindings.append(agent_bindings_item)

        environment_bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.environment_bindings, Unset):
            environment_bindings = []
            for environment_bindings_item_data in self.environment_bindings:
                environment_bindings_item = environment_bindings_item_data.to_dict()
                environment_bindings.append(environment_bindings_item)

        policy_scope_id = self.policy_scope_id

        approval_mode = self.approval_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if input_ is not UNSET:
            field_dict["input"] = input_
        if priority is not UNSET:
            field_dict["priority"] = priority
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if agent_bindings is not UNSET:
            field_dict["agent_bindings"] = agent_bindings
        if environment_bindings is not UNSET:
            field_dict["environment_bindings"] = environment_bindings
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if approval_mode is not UNSET:
            field_dict["approval_mode"] = approval_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_binding import WorkflowBinding

        d = dict(src_dict)
        registry_version_id = d.pop("registry_version_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        input_ = d.pop("input", UNSET)

        priority = d.pop("priority", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        _agent_bindings = d.pop("agent_bindings", UNSET)
        agent_bindings: list[WorkflowBinding] | Unset = UNSET
        if _agent_bindings is not UNSET:
            agent_bindings = []
            for agent_bindings_item_data in _agent_bindings:
                agent_bindings_item = WorkflowBinding.from_dict(
                    agent_bindings_item_data
                )

                agent_bindings.append(agent_bindings_item)

        _environment_bindings = d.pop("environment_bindings", UNSET)
        environment_bindings: list[WorkflowBinding] | Unset = UNSET
        if _environment_bindings is not UNSET:
            environment_bindings = []
            for environment_bindings_item_data in _environment_bindings:
                environment_bindings_item = WorkflowBinding.from_dict(
                    environment_bindings_item_data
                )

                environment_bindings.append(environment_bindings_item)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        approval_mode = d.pop("approval_mode", UNSET)

        create_workflow_execution_request = cls(
            registry_version_id=registry_version_id,
            workspace_id=workspace_id,
            input_=input_,
            priority=priority,
            idempotency_key=idempotency_key,
            agent_bindings=agent_bindings,
            environment_bindings=environment_bindings,
            policy_scope_id=policy_scope_id,
            approval_mode=approval_mode,
        )

        create_workflow_execution_request.additional_properties = d
        return create_workflow_execution_request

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
