from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_deployment_revision_spec_data_retention_policy import (
        AgentDeploymentRevisionSpecDataRetentionPolicy,
    )
    from ..models.agent_deployment_revision_spec_input_schema import (
        AgentDeploymentRevisionSpecInputSchema,
    )
    from ..models.agent_deployment_revision_spec_output_schema import (
        AgentDeploymentRevisionSpecOutputSchema,
    )
    from ..models.agent_deployment_revision_spec_placement_policy import (
        AgentDeploymentRevisionSpecPlacementPolicy,
    )


T = TypeVar("T", bound="AgentDeploymentRevisionSpec")


@_attrs_define
class AgentDeploymentRevisionSpec:
    """
    Attributes:
        workspace_agent_binding_id (str | Unset):
        workflow_registry_version_id (str | Unset):
        input_schema (AgentDeploymentRevisionSpecInputSchema | Unset):
        output_schema (AgentDeploymentRevisionSpecOutputSchema | Unset):
        input_media_types (list[str] | Unset):
        output_media_types (list[str] | Unset):
        placement_policy (AgentDeploymentRevisionSpecPlacementPolicy | Unset):
        data_retention_policy (AgentDeploymentRevisionSpecDataRetentionPolicy | Unset):
        approval_mode (str | Unset):
        max_concurrency (int | Unset):
        timeout (str | Unset):
    """

    workspace_agent_binding_id: str | Unset = UNSET
    workflow_registry_version_id: str | Unset = UNSET
    input_schema: AgentDeploymentRevisionSpecInputSchema | Unset = UNSET
    output_schema: AgentDeploymentRevisionSpecOutputSchema | Unset = UNSET
    input_media_types: list[str] | Unset = UNSET
    output_media_types: list[str] | Unset = UNSET
    placement_policy: AgentDeploymentRevisionSpecPlacementPolicy | Unset = UNSET
    data_retention_policy: AgentDeploymentRevisionSpecDataRetentionPolicy | Unset = (
        UNSET
    )
    approval_mode: str | Unset = UNSET
    max_concurrency: int | Unset = UNSET
    timeout: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_agent_binding_id = self.workspace_agent_binding_id

        workflow_registry_version_id = self.workflow_registry_version_id

        input_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_schema, Unset):
            input_schema = self.input_schema.to_dict()

        output_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output_schema, Unset):
            output_schema = self.output_schema.to_dict()

        input_media_types: list[str] | Unset = UNSET
        if not isinstance(self.input_media_types, Unset):
            input_media_types = self.input_media_types

        output_media_types: list[str] | Unset = UNSET
        if not isinstance(self.output_media_types, Unset):
            output_media_types = self.output_media_types

        placement_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.placement_policy, Unset):
            placement_policy = self.placement_policy.to_dict()

        data_retention_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_retention_policy, Unset):
            data_retention_policy = self.data_retention_policy.to_dict()

        approval_mode = self.approval_mode

        max_concurrency = self.max_concurrency

        timeout = self.timeout

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if workflow_registry_version_id is not UNSET:
            field_dict["workflow_registry_version_id"] = workflow_registry_version_id
        if input_schema is not UNSET:
            field_dict["input_schema"] = input_schema
        if output_schema is not UNSET:
            field_dict["output_schema"] = output_schema
        if input_media_types is not UNSET:
            field_dict["input_media_types"] = input_media_types
        if output_media_types is not UNSET:
            field_dict["output_media_types"] = output_media_types
        if placement_policy is not UNSET:
            field_dict["placement_policy"] = placement_policy
        if data_retention_policy is not UNSET:
            field_dict["data_retention_policy"] = data_retention_policy
        if approval_mode is not UNSET:
            field_dict["approval_mode"] = approval_mode
        if max_concurrency is not UNSET:
            field_dict["max_concurrency"] = max_concurrency
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_deployment_revision_spec_data_retention_policy import (
            AgentDeploymentRevisionSpecDataRetentionPolicy,
        )
        from ..models.agent_deployment_revision_spec_input_schema import (
            AgentDeploymentRevisionSpecInputSchema,
        )
        from ..models.agent_deployment_revision_spec_output_schema import (
            AgentDeploymentRevisionSpecOutputSchema,
        )
        from ..models.agent_deployment_revision_spec_placement_policy import (
            AgentDeploymentRevisionSpecPlacementPolicy,
        )

        d = dict(src_dict)
        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        workflow_registry_version_id = d.pop("workflow_registry_version_id", UNSET)

        _input_schema = d.pop("input_schema", UNSET)
        input_schema: AgentDeploymentRevisionSpecInputSchema | Unset
        if isinstance(_input_schema, Unset):
            input_schema = UNSET
        else:
            input_schema = AgentDeploymentRevisionSpecInputSchema.from_dict(
                _input_schema
            )

        _output_schema = d.pop("output_schema", UNSET)
        output_schema: AgentDeploymentRevisionSpecOutputSchema | Unset
        if isinstance(_output_schema, Unset):
            output_schema = UNSET
        else:
            output_schema = AgentDeploymentRevisionSpecOutputSchema.from_dict(
                _output_schema
            )

        input_media_types = cast(list[str], d.pop("input_media_types", UNSET))

        output_media_types = cast(list[str], d.pop("output_media_types", UNSET))

        _placement_policy = d.pop("placement_policy", UNSET)
        placement_policy: AgentDeploymentRevisionSpecPlacementPolicy | Unset
        if isinstance(_placement_policy, Unset):
            placement_policy = UNSET
        else:
            placement_policy = AgentDeploymentRevisionSpecPlacementPolicy.from_dict(
                _placement_policy
            )

        _data_retention_policy = d.pop("data_retention_policy", UNSET)
        data_retention_policy: AgentDeploymentRevisionSpecDataRetentionPolicy | Unset
        if isinstance(_data_retention_policy, Unset):
            data_retention_policy = UNSET
        else:
            data_retention_policy = (
                AgentDeploymentRevisionSpecDataRetentionPolicy.from_dict(
                    _data_retention_policy
                )
            )

        approval_mode = d.pop("approval_mode", UNSET)

        max_concurrency = d.pop("max_concurrency", UNSET)

        timeout = d.pop("timeout", UNSET)

        agent_deployment_revision_spec = cls(
            workspace_agent_binding_id=workspace_agent_binding_id,
            workflow_registry_version_id=workflow_registry_version_id,
            input_schema=input_schema,
            output_schema=output_schema,
            input_media_types=input_media_types,
            output_media_types=output_media_types,
            placement_policy=placement_policy,
            data_retention_policy=data_retention_policy,
            approval_mode=approval_mode,
            max_concurrency=max_concurrency,
            timeout=timeout,
        )

        agent_deployment_revision_spec.additional_properties = d
        return agent_deployment_revision_spec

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
