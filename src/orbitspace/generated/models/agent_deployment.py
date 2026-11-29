from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_deployment_revision import AgentDeploymentRevision


T = TypeVar("T", bound="AgentDeployment")


@_attrs_define
class AgentDeployment:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        workspace_id (str | Unset):
        policy_scope_id (str | Unset):
        key (str | Unset):
        name (str | Unset):
        description (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        current_revision (AgentDeploymentRevision | Unset):
        created_by (str | Unset):
        disabled_by (str | Unset):
        disabled_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    key: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    current_revision: AgentDeploymentRevision | Unset = UNSET
    created_by: str | Unset = UNSET
    disabled_by: str | Unset = UNSET
    disabled_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        workspace_id = self.workspace_id

        policy_scope_id = self.policy_scope_id

        key = self.key

        name = self.name

        description = self.description

        status = self.status

        state_version = self.state_version

        current_revision: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_revision, Unset):
            current_revision = self.current_revision.to_dict()

        created_by = self.created_by

        disabled_by = self.disabled_by

        disabled_at: str | Unset = UNSET
        if not isinstance(self.disabled_at, Unset):
            disabled_at = self.disabled_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if current_revision is not UNSET:
            field_dict["current_revision"] = current_revision
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if disabled_by is not UNSET:
            field_dict["disabled_by"] = disabled_by
        if disabled_at is not UNSET:
            field_dict["disabled_at"] = disabled_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_deployment_revision import AgentDeploymentRevision

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        _current_revision = d.pop("current_revision", UNSET)
        current_revision: AgentDeploymentRevision | Unset
        if isinstance(_current_revision, Unset):
            current_revision = UNSET
        else:
            current_revision = AgentDeploymentRevision.from_dict(_current_revision)

        created_by = d.pop("created_by", UNSET)

        disabled_by = d.pop("disabled_by", UNSET)

        _disabled_at = d.pop("disabled_at", UNSET)
        disabled_at: datetime.datetime | Unset
        if isinstance(_disabled_at, Unset):
            disabled_at = UNSET
        else:
            disabled_at = isoparse(_disabled_at)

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

        agent_deployment = cls(
            id=id,
            tenant_id=tenant_id,
            workspace_id=workspace_id,
            policy_scope_id=policy_scope_id,
            key=key,
            name=name,
            description=description,
            status=status,
            state_version=state_version,
            current_revision=current_revision,
            created_by=created_by,
            disabled_by=disabled_by,
            disabled_at=disabled_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        agent_deployment.additional_properties = d
        return agent_deployment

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
