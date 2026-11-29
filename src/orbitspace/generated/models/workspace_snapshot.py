from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workspace_snapshot_entry import WorkspaceSnapshotEntry


T = TypeVar("T", bound="WorkspaceSnapshot")


@_attrs_define
class WorkspaceSnapshot:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        workspace_id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        parent_snapshot_id (str | Unset):
        generation (str | Unset):
        fence (str | Unset):
        manifest_version (int | Unset):
        manifest_digest (str | Unset):
        entries (list[WorkspaceSnapshotEntry] | Unset):
        object_count (int | Unset):
        total_bytes (str | Unset):
        status (str | Unset):
        ready_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        worktree_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    parent_snapshot_id: str | Unset = UNSET
    generation: str | Unset = UNSET
    fence: str | Unset = UNSET
    manifest_version: int | Unset = UNSET
    manifest_digest: str | Unset = UNSET
    entries: list[WorkspaceSnapshotEntry] | Unset = UNSET
    object_count: int | Unset = UNSET
    total_bytes: str | Unset = UNSET
    status: str | Unset = UNSET
    ready_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    worktree_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        workspace_id = self.workspace_id

        task_id = self.task_id

        run_id = self.run_id

        parent_snapshot_id = self.parent_snapshot_id

        generation = self.generation

        fence = self.fence

        manifest_version = self.manifest_version

        manifest_digest = self.manifest_digest

        entries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item = entries_item_data.to_dict()
                entries.append(entries_item)

        object_count = self.object_count

        total_bytes = self.total_bytes

        status = self.status

        ready_at: str | Unset = UNSET
        if not isinstance(self.ready_at, Unset):
            ready_at = self.ready_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        worktree_id = self.worktree_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if parent_snapshot_id is not UNSET:
            field_dict["parent_snapshot_id"] = parent_snapshot_id
        if generation is not UNSET:
            field_dict["generation"] = generation
        if fence is not UNSET:
            field_dict["fence"] = fence
        if manifest_version is not UNSET:
            field_dict["manifest_version"] = manifest_version
        if manifest_digest is not UNSET:
            field_dict["manifest_digest"] = manifest_digest
        if entries is not UNSET:
            field_dict["entries"] = entries
        if object_count is not UNSET:
            field_dict["object_count"] = object_count
        if total_bytes is not UNSET:
            field_dict["total_bytes"] = total_bytes
        if status is not UNSET:
            field_dict["status"] = status
        if ready_at is not UNSET:
            field_dict["ready_at"] = ready_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if worktree_id is not UNSET:
            field_dict["worktree_id"] = worktree_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workspace_snapshot_entry import WorkspaceSnapshotEntry

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        parent_snapshot_id = d.pop("parent_snapshot_id", UNSET)

        generation = d.pop("generation", UNSET)

        fence = d.pop("fence", UNSET)

        manifest_version = d.pop("manifest_version", UNSET)

        manifest_digest = d.pop("manifest_digest", UNSET)

        _entries = d.pop("entries", UNSET)
        entries: list[WorkspaceSnapshotEntry] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:
                entries_item = WorkspaceSnapshotEntry.from_dict(entries_item_data)

                entries.append(entries_item)

        object_count = d.pop("object_count", UNSET)

        total_bytes = d.pop("total_bytes", UNSET)

        status = d.pop("status", UNSET)

        _ready_at = d.pop("ready_at", UNSET)
        ready_at: datetime.datetime | Unset
        if isinstance(_ready_at, Unset):
            ready_at = UNSET
        else:
            ready_at = isoparse(_ready_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        worktree_id = d.pop("worktree_id", UNSET)

        workspace_snapshot = cls(
            id=id,
            tenant_id=tenant_id,
            workspace_id=workspace_id,
            task_id=task_id,
            run_id=run_id,
            parent_snapshot_id=parent_snapshot_id,
            generation=generation,
            fence=fence,
            manifest_version=manifest_version,
            manifest_digest=manifest_digest,
            entries=entries,
            object_count=object_count,
            total_bytes=total_bytes,
            status=status,
            ready_at=ready_at,
            created_at=created_at,
            worktree_id=worktree_id,
        )

        workspace_snapshot.additional_properties = d
        return workspace_snapshot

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
