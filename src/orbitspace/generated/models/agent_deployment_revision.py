from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_deployment_revision_data_retention_policy import (
        AgentDeploymentRevisionDataRetentionPolicy,
    )
    from ..models.agent_deployment_revision_input_schema import (
        AgentDeploymentRevisionInputSchema,
    )
    from ..models.agent_deployment_revision_output_schema import (
        AgentDeploymentRevisionOutputSchema,
    )
    from ..models.agent_deployment_revision_placement_policy import (
        AgentDeploymentRevisionPlacementPolicy,
    )


T = TypeVar("T", bound="AgentDeploymentRevision")


@_attrs_define
class AgentDeploymentRevision:
    """
    Attributes:
        id (str | Unset):
        deployment_id (str | Unset):
        revision (int | Unset):
        workspace_agent_binding_id (str | Unset):
        agent_version_id (str | Unset):
        environment_version_id (str | Unset):
        workflow_registry_version_id (str | Unset):
        input_schema (AgentDeploymentRevisionInputSchema | Unset):
        output_schema (AgentDeploymentRevisionOutputSchema | Unset):
        input_media_types (list[str] | Unset):
        output_media_types (list[str] | Unset):
        placement_policy (AgentDeploymentRevisionPlacementPolicy | Unset):
        data_retention_policy (AgentDeploymentRevisionDataRetentionPolicy | Unset):
        approval_mode (str | Unset):
        max_concurrency (int | Unset):
        timeout (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    deployment_id: str | Unset = UNSET
    revision: int | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    workflow_registry_version_id: str | Unset = UNSET
    input_schema: AgentDeploymentRevisionInputSchema | Unset = UNSET
    output_schema: AgentDeploymentRevisionOutputSchema | Unset = UNSET
    input_media_types: list[str] | Unset = UNSET
    output_media_types: list[str] | Unset = UNSET
    placement_policy: AgentDeploymentRevisionPlacementPolicy | Unset = UNSET
    data_retention_policy: AgentDeploymentRevisionDataRetentionPolicy | Unset = UNSET
    approval_mode: str | Unset = UNSET
    max_concurrency: int | Unset = UNSET
    timeout: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        deployment_id = self.deployment_id

        revision = self.revision

        workspace_agent_binding_id = self.workspace_agent_binding_id

        agent_version_id = self.agent_version_id

        environment_version_id = self.environment_version_id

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

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if deployment_id is not UNSET:
            field_dict["deployment_id"] = deployment_id
        if revision is not UNSET:
            field_dict["revision"] = revision
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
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
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_deployment_revision_data_retention_policy import (
            AgentDeploymentRevisionDataRetentionPolicy,
        )
        from ..models.agent_deployment_revision_input_schema import (
            AgentDeploymentRevisionInputSchema,
        )
        from ..models.agent_deployment_revision_output_schema import (
            AgentDeploymentRevisionOutputSchema,
        )
        from ..models.agent_deployment_revision_placement_policy import (
            AgentDeploymentRevisionPlacementPolicy,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        deployment_id = d.pop("deployment_id", UNSET)

        revision = d.pop("revision", UNSET)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        workflow_registry_version_id = d.pop("workflow_registry_version_id", UNSET)

        _input_schema = d.pop("input_schema", UNSET)
        input_schema: AgentDeploymentRevisionInputSchema | Unset
        if isinstance(_input_schema, Unset):
            input_schema = UNSET
        else:
            input_schema = AgentDeploymentRevisionInputSchema.from_dict(_input_schema)

        _output_schema = d.pop("output_schema", UNSET)
        output_schema: AgentDeploymentRevisionOutputSchema | Unset
        if isinstance(_output_schema, Unset):
            output_schema = UNSET
        else:
            output_schema = AgentDeploymentRevisionOutputSchema.from_dict(
                _output_schema
            )

        input_media_types = cast(list[str], d.pop("input_media_types", UNSET))

        output_media_types = cast(list[str], d.pop("output_media_types", UNSET))

        _placement_policy = d.pop("placement_policy", UNSET)
        placement_policy: AgentDeploymentRevisionPlacementPolicy | Unset
        if isinstance(_placement_policy, Unset):
            placement_policy = UNSET
        else:
            placement_policy = AgentDeploymentRevisionPlacementPolicy.from_dict(
                _placement_policy
            )

        _data_retention_policy = d.pop("data_retention_policy", UNSET)
        data_retention_policy: AgentDeploymentRevisionDataRetentionPolicy | Unset
        if isinstance(_data_retention_policy, Unset):
            data_retention_policy = UNSET
        else:
            data_retention_policy = (
                AgentDeploymentRevisionDataRetentionPolicy.from_dict(
                    _data_retention_policy
                )
            )

        approval_mode = d.pop("approval_mode", UNSET)

        max_concurrency = d.pop("max_concurrency", UNSET)

        timeout = d.pop("timeout", UNSET)

        created_by = d.pop("created_by", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        agent_deployment_revision = cls(
            id=id,
            deployment_id=deployment_id,
            revision=revision,
            workspace_agent_binding_id=workspace_agent_binding_id,
            agent_version_id=agent_version_id,
            environment_version_id=environment_version_id,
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
            created_by=created_by,
            created_at=created_at,
        )

        agent_deployment_revision.additional_properties = d
        return agent_deployment_revision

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
