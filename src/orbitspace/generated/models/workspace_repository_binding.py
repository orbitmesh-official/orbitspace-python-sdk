from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_repository import SourceRepository
    from ..models.source_repository_grant import SourceRepositoryGrant


T = TypeVar("T", bound="WorkspaceRepositoryBinding")


@_attrs_define
class WorkspaceRepositoryBinding:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        workspace_id (str | Unset):
        repository_id (str | Unset):
        key (str | Unset):
        mount_path (str | Unset):
        source_ref (str | Unset):
        resolved_commit (str | Unset):
        primary (bool | Unset):
        state_version (str | Unset):
        resolved_at (datetime.datetime | Unset):
        created_by (str | Unset):
        archived_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        repository (SourceRepository | Unset):
        repository_grant_id (str | Unset):
        access_mode (str | Unset):
        grant_state_version (str | Unset):
        repository_grant (SourceRepositoryGrant | Unset):
        resolved_ref (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    repository_id: str | Unset = UNSET
    key: str | Unset = UNSET
    mount_path: str | Unset = UNSET
    source_ref: str | Unset = UNSET
    resolved_commit: str | Unset = UNSET
    primary: bool | Unset = UNSET
    state_version: str | Unset = UNSET
    resolved_at: datetime.datetime | Unset = UNSET
    created_by: str | Unset = UNSET
    archived_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    repository: SourceRepository | Unset = UNSET
    repository_grant_id: str | Unset = UNSET
    access_mode: str | Unset = UNSET
    grant_state_version: str | Unset = UNSET
    repository_grant: SourceRepositoryGrant | Unset = UNSET
    resolved_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        workspace_id = self.workspace_id

        repository_id = self.repository_id

        key = self.key

        mount_path = self.mount_path

        source_ref = self.source_ref

        resolved_commit = self.resolved_commit

        primary = self.primary

        state_version = self.state_version

        resolved_at: str | Unset = UNSET
        if not isinstance(self.resolved_at, Unset):
            resolved_at = self.resolved_at.isoformat()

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

        repository: dict[str, Any] | Unset = UNSET
        if not isinstance(self.repository, Unset):
            repository = self.repository.to_dict()

        repository_grant_id = self.repository_grant_id

        access_mode = self.access_mode

        grant_state_version = self.grant_state_version

        repository_grant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.repository_grant, Unset):
            repository_grant = self.repository_grant.to_dict()

        resolved_ref = self.resolved_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if key is not UNSET:
            field_dict["key"] = key
        if mount_path is not UNSET:
            field_dict["mount_path"] = mount_path
        if source_ref is not UNSET:
            field_dict["source_ref"] = source_ref
        if resolved_commit is not UNSET:
            field_dict["resolved_commit"] = resolved_commit
        if primary is not UNSET:
            field_dict["primary"] = primary
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if resolved_at is not UNSET:
            field_dict["resolved_at"] = resolved_at
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if repository is not UNSET:
            field_dict["repository"] = repository
        if repository_grant_id is not UNSET:
            field_dict["repository_grant_id"] = repository_grant_id
        if access_mode is not UNSET:
            field_dict["access_mode"] = access_mode
        if grant_state_version is not UNSET:
            field_dict["grant_state_version"] = grant_state_version
        if repository_grant is not UNSET:
            field_dict["repository_grant"] = repository_grant
        if resolved_ref is not UNSET:
            field_dict["resolved_ref"] = resolved_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_repository import SourceRepository
        from ..models.source_repository_grant import SourceRepositoryGrant

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        repository_id = d.pop("repository_id", UNSET)

        key = d.pop("key", UNSET)

        mount_path = d.pop("mount_path", UNSET)

        source_ref = d.pop("source_ref", UNSET)

        resolved_commit = d.pop("resolved_commit", UNSET)

        primary = d.pop("primary", UNSET)

        state_version = d.pop("state_version", UNSET)

        _resolved_at = d.pop("resolved_at", UNSET)
        resolved_at: datetime.datetime | Unset
        if isinstance(_resolved_at, Unset):
            resolved_at = UNSET
        else:
            resolved_at = isoparse(_resolved_at)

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

        _repository = d.pop("repository", UNSET)
        repository: SourceRepository | Unset
        if isinstance(_repository, Unset):
            repository = UNSET
        else:
            repository = SourceRepository.from_dict(_repository)

        repository_grant_id = d.pop("repository_grant_id", UNSET)

        access_mode = d.pop("access_mode", UNSET)

        grant_state_version = d.pop("grant_state_version", UNSET)

        _repository_grant = d.pop("repository_grant", UNSET)
        repository_grant: SourceRepositoryGrant | Unset
        if isinstance(_repository_grant, Unset):
            repository_grant = UNSET
        else:
            repository_grant = SourceRepositoryGrant.from_dict(_repository_grant)

        resolved_ref = d.pop("resolved_ref", UNSET)

        workspace_repository_binding = cls(
            id=id,
            tenant_id=tenant_id,
            workspace_id=workspace_id,
            repository_id=repository_id,
            key=key,
            mount_path=mount_path,
            source_ref=source_ref,
            resolved_commit=resolved_commit,
            primary=primary,
            state_version=state_version,
            resolved_at=resolved_at,
            created_by=created_by,
            archived_at=archived_at,
            created_at=created_at,
            updated_at=updated_at,
            repository=repository,
            repository_grant_id=repository_grant_id,
            access_mode=access_mode,
            grant_state_version=grant_state_version,
            repository_grant=repository_grant,
            resolved_ref=resolved_ref,
        )

        workspace_repository_binding.additional_properties = d
        return workspace_repository_binding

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
