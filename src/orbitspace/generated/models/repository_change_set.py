from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_changed_path import RepositoryChangedPath


T = TypeVar("T", bound="RepositoryChangeSet")


@_attrs_define
class RepositoryChangeSet:
    """
    Attributes:
        binding_id (str | Unset):
        repository_id (str | Unset):
        key (str | Unset):
        mount_path (str | Unset):
        base_commit (str | Unset):
        head_commit (str | Unset):
        dirty (bool | Unset):
        conflicted (bool | Unset):
        ahead_count (str | Unset):
        changed_paths (list[RepositoryChangedPath] | Unset):
        insertions (str | Unset):
        deletions (str | Unset):
        patch_artifact_id (str | Unset):
        patch_complete (bool | Unset): False means untracked files or a size limit prevented the patch Artifact
             from representing every changed byte. Workspace Snapshot remains the
             durable source for those files.
        status_digest (str | Unset): Digest of the versioned canonical Git base, HEAD, porcelain status and
             tracked binary diff captured when the Run completed.
        checkout_id (str | Unset): The operation ID and monotonic Worktree fence under which this state was
             captured. They let the Control Plane reject a late completion from an old
             Worker after another Host has acquired the Worktree.
        checkout_fence (str | Unset):
    """

    binding_id: str | Unset = UNSET
    repository_id: str | Unset = UNSET
    key: str | Unset = UNSET
    mount_path: str | Unset = UNSET
    base_commit: str | Unset = UNSET
    head_commit: str | Unset = UNSET
    dirty: bool | Unset = UNSET
    conflicted: bool | Unset = UNSET
    ahead_count: str | Unset = UNSET
    changed_paths: list[RepositoryChangedPath] | Unset = UNSET
    insertions: str | Unset = UNSET
    deletions: str | Unset = UNSET
    patch_artifact_id: str | Unset = UNSET
    patch_complete: bool | Unset = UNSET
    status_digest: str | Unset = UNSET
    checkout_id: str | Unset = UNSET
    checkout_fence: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding_id = self.binding_id

        repository_id = self.repository_id

        key = self.key

        mount_path = self.mount_path

        base_commit = self.base_commit

        head_commit = self.head_commit

        dirty = self.dirty

        conflicted = self.conflicted

        ahead_count = self.ahead_count

        changed_paths: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changed_paths, Unset):
            changed_paths = []
            for changed_paths_item_data in self.changed_paths:
                changed_paths_item = changed_paths_item_data.to_dict()
                changed_paths.append(changed_paths_item)

        insertions = self.insertions

        deletions = self.deletions

        patch_artifact_id = self.patch_artifact_id

        patch_complete = self.patch_complete

        status_digest = self.status_digest

        checkout_id = self.checkout_id

        checkout_fence = self.checkout_fence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if binding_id is not UNSET:
            field_dict["binding_id"] = binding_id
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if key is not UNSET:
            field_dict["key"] = key
        if mount_path is not UNSET:
            field_dict["mount_path"] = mount_path
        if base_commit is not UNSET:
            field_dict["base_commit"] = base_commit
        if head_commit is not UNSET:
            field_dict["head_commit"] = head_commit
        if dirty is not UNSET:
            field_dict["dirty"] = dirty
        if conflicted is not UNSET:
            field_dict["conflicted"] = conflicted
        if ahead_count is not UNSET:
            field_dict["ahead_count"] = ahead_count
        if changed_paths is not UNSET:
            field_dict["changed_paths"] = changed_paths
        if insertions is not UNSET:
            field_dict["insertions"] = insertions
        if deletions is not UNSET:
            field_dict["deletions"] = deletions
        if patch_artifact_id is not UNSET:
            field_dict["patch_artifact_id"] = patch_artifact_id
        if patch_complete is not UNSET:
            field_dict["patch_complete"] = patch_complete
        if status_digest is not UNSET:
            field_dict["status_digest"] = status_digest
        if checkout_id is not UNSET:
            field_dict["checkout_id"] = checkout_id
        if checkout_fence is not UNSET:
            field_dict["checkout_fence"] = checkout_fence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_changed_path import RepositoryChangedPath

        d = dict(src_dict)
        binding_id = d.pop("binding_id", UNSET)

        repository_id = d.pop("repository_id", UNSET)

        key = d.pop("key", UNSET)

        mount_path = d.pop("mount_path", UNSET)

        base_commit = d.pop("base_commit", UNSET)

        head_commit = d.pop("head_commit", UNSET)

        dirty = d.pop("dirty", UNSET)

        conflicted = d.pop("conflicted", UNSET)

        ahead_count = d.pop("ahead_count", UNSET)

        _changed_paths = d.pop("changed_paths", UNSET)
        changed_paths: list[RepositoryChangedPath] | Unset = UNSET
        if _changed_paths is not UNSET:
            changed_paths = []
            for changed_paths_item_data in _changed_paths:
                changed_paths_item = RepositoryChangedPath.from_dict(
                    changed_paths_item_data
                )

                changed_paths.append(changed_paths_item)

        insertions = d.pop("insertions", UNSET)

        deletions = d.pop("deletions", UNSET)

        patch_artifact_id = d.pop("patch_artifact_id", UNSET)

        patch_complete = d.pop("patch_complete", UNSET)

        status_digest = d.pop("status_digest", UNSET)

        checkout_id = d.pop("checkout_id", UNSET)

        checkout_fence = d.pop("checkout_fence", UNSET)

        repository_change_set = cls(
            binding_id=binding_id,
            repository_id=repository_id,
            key=key,
            mount_path=mount_path,
            base_commit=base_commit,
            head_commit=head_commit,
            dirty=dirty,
            conflicted=conflicted,
            ahead_count=ahead_count,
            changed_paths=changed_paths,
            insertions=insertions,
            deletions=deletions,
            patch_artifact_id=patch_artifact_id,
            patch_complete=patch_complete,
            status_digest=status_digest,
            checkout_id=checkout_id,
            checkout_fence=checkout_fence,
        )

        repository_change_set.additional_properties = d
        return repository_change_set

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
