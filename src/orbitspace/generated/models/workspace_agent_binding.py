from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_invocation_config import ModelInvocationConfig


T = TypeVar("T", bound="WorkspaceAgentBinding")


@_attrs_define
class WorkspaceAgentBinding:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        workspace_id (str | Unset):
        agent_version_id (str | Unset):
        environment_version_id (str | Unset):
        role (str | Unset):
        model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
            and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        created_by (str | Unset):
        archived_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        key (str | Unset):
        agent_id (str | Unset):
        agent_environment_id (str | Unset):
        default_coordinator (bool | Unset):
        state_version (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    role: str | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    created_by: str | Unset = UNSET
    archived_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    key: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    agent_environment_id: str | Unset = UNSET
    default_coordinator: bool | Unset = UNSET
    state_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        workspace_id = self.workspace_id

        agent_version_id = self.agent_version_id

        environment_version_id = self.environment_version_id

        role = self.role

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        created_by = self.created_by

        archived_at: str | Unset = UNSET
        if not isinstance(self.archived_at, Unset):
            archived_at = self.archived_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        key = self.key

        agent_id = self.agent_id

        agent_environment_id = self.agent_environment_id

        default_coordinator = self.default_coordinator

        state_version = self.state_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if role is not UNSET:
            field_dict["role"] = role
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if key is not UNSET:
            field_dict["key"] = key
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if agent_environment_id is not UNSET:
            field_dict["agent_environment_id"] = agent_environment_id
        if default_coordinator is not UNSET:
            field_dict["default_coordinator"] = default_coordinator
        if state_version is not UNSET:
            field_dict["state_version"] = state_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        role = d.pop("role", UNSET)

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        created_by = d.pop("created_by", UNSET)

        _archived_at = d.pop("archived_at", UNSET)
        archived_at: datetime.datetime | Unset
        if isinstance(_archived_at, Unset):
            archived_at = UNSET
        else:
            archived_at = isoparse(_archived_at)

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

        key = d.pop("key", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        agent_environment_id = d.pop("agent_environment_id", UNSET)

        default_coordinator = d.pop("default_coordinator", UNSET)

        state_version = d.pop("state_version", UNSET)

        workspace_agent_binding = cls(
            id=id,
            tenant_id=tenant_id,
            workspace_id=workspace_id,
            agent_version_id=agent_version_id,
            environment_version_id=environment_version_id,
            role=role,
            model_config=model_config,
            created_by=created_by,
            archived_at=archived_at,
            created_at=created_at,
            updated_at=updated_at,
            key=key,
            agent_id=agent_id,
            agent_environment_id=agent_environment_id,
            default_coordinator=default_coordinator,
            state_version=state_version,
        )

        workspace_agent_binding.additional_properties = d
        return workspace_agent_binding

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
