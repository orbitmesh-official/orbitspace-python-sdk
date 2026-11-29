from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Worktree")


@_attrs_define
class Worktree:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        workspace_id (str | Unset):
        key (str | Unset):
        name (str | Unset):
        status (str | Unset):
        base_worktree_id (str | Unset):
        base_snapshot_id (str | Unset):
        current_snapshot_id (str | Unset):
        snapshot_generation (str | Unset):
        state_version (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    key: str | Unset = UNSET
    name: str | Unset = UNSET
    status: str | Unset = UNSET
    base_worktree_id: str | Unset = UNSET
    base_snapshot_id: str | Unset = UNSET
    current_snapshot_id: str | Unset = UNSET
    snapshot_generation: str | Unset = UNSET
    state_version: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        workspace_id = self.workspace_id

        key = self.key

        name = self.name

        status = self.status

        base_worktree_id = self.base_worktree_id

        base_snapshot_id = self.base_snapshot_id

        current_snapshot_id = self.current_snapshot_id

        snapshot_generation = self.snapshot_generation

        state_version = self.state_version

        created_by = self.created_by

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
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if base_worktree_id is not UNSET:
            field_dict["base_worktree_id"] = base_worktree_id
        if base_snapshot_id is not UNSET:
            field_dict["base_snapshot_id"] = base_snapshot_id
        if current_snapshot_id is not UNSET:
            field_dict["current_snapshot_id"] = current_snapshot_id
        if snapshot_generation is not UNSET:
            field_dict["snapshot_generation"] = snapshot_generation
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        status = d.pop("status", UNSET)

        base_worktree_id = d.pop("base_worktree_id", UNSET)

        base_snapshot_id = d.pop("base_snapshot_id", UNSET)

        current_snapshot_id = d.pop("current_snapshot_id", UNSET)

        snapshot_generation = d.pop("snapshot_generation", UNSET)

        state_version = d.pop("state_version", UNSET)

        created_by = d.pop("created_by", UNSET)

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

        worktree = cls(
            id=id,
            tenant_id=tenant_id,
            workspace_id=workspace_id,
            key=key,
            name=name,
            status=status,
            base_worktree_id=base_worktree_id,
            base_snapshot_id=base_snapshot_id,
            current_snapshot_id=current_snapshot_id,
            snapshot_generation=snapshot_generation,
            state_version=state_version,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        worktree.additional_properties = d
        return worktree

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
