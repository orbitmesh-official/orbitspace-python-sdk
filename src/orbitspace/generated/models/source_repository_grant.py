from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_repository import SourceRepository


T = TypeVar("T", bound="SourceRepositoryGrant")


@_attrs_define
class SourceRepositoryGrant:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        repository_id (str | Unset):
        policy_scope_id (str | Unset):
        access_mode (str | Unset):
        allowed_ref_patterns (list[str] | Unset):
        denied_ref_patterns (list[str] | Unset):
        allow_submodules (bool | Unset):
        allow_lfs (bool | Unset):
        publication_policy_ref (str | Unset):
        state_version (str | Unset):
        status (str | Unset):
        created_by (str | Unset):
        revoked_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        repository (SourceRepository | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    repository_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    access_mode: str | Unset = UNSET
    allowed_ref_patterns: list[str] | Unset = UNSET
    denied_ref_patterns: list[str] | Unset = UNSET
    allow_submodules: bool | Unset = UNSET
    allow_lfs: bool | Unset = UNSET
    publication_policy_ref: str | Unset = UNSET
    state_version: str | Unset = UNSET
    status: str | Unset = UNSET
    created_by: str | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    repository: SourceRepository | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        repository_id = self.repository_id

        policy_scope_id = self.policy_scope_id

        access_mode = self.access_mode

        allowed_ref_patterns: list[str] | Unset = UNSET
        if not isinstance(self.allowed_ref_patterns, Unset):
            allowed_ref_patterns = self.allowed_ref_patterns

        denied_ref_patterns: list[str] | Unset = UNSET
        if not isinstance(self.denied_ref_patterns, Unset):
            denied_ref_patterns = self.denied_ref_patterns

        allow_submodules = self.allow_submodules

        allow_lfs = self.allow_lfs

        publication_policy_ref = self.publication_policy_ref

        state_version = self.state_version

        status = self.status

        created_by = self.created_by

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        repository: dict[str, Any] | Unset = UNSET
        if not isinstance(self.repository, Unset):
            repository = self.repository.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if access_mode is not UNSET:
            field_dict["access_mode"] = access_mode
        if allowed_ref_patterns is not UNSET:
            field_dict["allowed_ref_patterns"] = allowed_ref_patterns
        if denied_ref_patterns is not UNSET:
            field_dict["denied_ref_patterns"] = denied_ref_patterns
        if allow_submodules is not UNSET:
            field_dict["allow_submodules"] = allow_submodules
        if allow_lfs is not UNSET:
            field_dict["allow_lfs"] = allow_lfs
        if publication_policy_ref is not UNSET:
            field_dict["publication_policy_ref"] = publication_policy_ref
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if status is not UNSET:
            field_dict["status"] = status
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if repository is not UNSET:
            field_dict["repository"] = repository

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_repository import SourceRepository

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        repository_id = d.pop("repository_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        access_mode = d.pop("access_mode", UNSET)

        allowed_ref_patterns = cast(list[str], d.pop("allowed_ref_patterns", UNSET))

        denied_ref_patterns = cast(list[str], d.pop("denied_ref_patterns", UNSET))

        allow_submodules = d.pop("allow_submodules", UNSET)

        allow_lfs = d.pop("allow_lfs", UNSET)

        publication_policy_ref = d.pop("publication_policy_ref", UNSET)

        state_version = d.pop("state_version", UNSET)

        status = d.pop("status", UNSET)

        created_by = d.pop("created_by", UNSET)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = isoparse(_revoked_at)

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

        source_repository_grant = cls(
            id=id,
            tenant_id=tenant_id,
            repository_id=repository_id,
            policy_scope_id=policy_scope_id,
            access_mode=access_mode,
            allowed_ref_patterns=allowed_ref_patterns,
            denied_ref_patterns=denied_ref_patterns,
            allow_submodules=allow_submodules,
            allow_lfs=allow_lfs,
            publication_policy_ref=publication_policy_ref,
            state_version=state_version,
            status=status,
            created_by=created_by,
            revoked_at=revoked_at,
            created_at=created_at,
            updated_at=updated_at,
            repository=repository,
        )

        source_repository_grant.additional_properties = d
        return source_repository_grant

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
