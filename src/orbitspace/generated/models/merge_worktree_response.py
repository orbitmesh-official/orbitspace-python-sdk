from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workspace_snapshot import WorkspaceSnapshot
    from ..models.worktree import Worktree


T = TypeVar("T", bound="MergeWorktreeResponse")


@_attrs_define
class MergeWorktreeResponse:
    """
    Attributes:
        merged (bool | Unset):
        source (Worktree | Unset):
        target (Worktree | Unset):
        snapshot (WorkspaceSnapshot | Unset):
        conflict_paths (list[str] | Unset):
    """

    merged: bool | Unset = UNSET
    source: Worktree | Unset = UNSET
    target: Worktree | Unset = UNSET
    snapshot: WorkspaceSnapshot | Unset = UNSET
    conflict_paths: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        merged = self.merged

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target, Unset):
            target = self.target.to_dict()

        snapshot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.snapshot, Unset):
            snapshot = self.snapshot.to_dict()

        conflict_paths: list[str] | Unset = UNSET
        if not isinstance(self.conflict_paths, Unset):
            conflict_paths = self.conflict_paths

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if merged is not UNSET:
            field_dict["merged"] = merged
        if source is not UNSET:
            field_dict["source"] = source
        if target is not UNSET:
            field_dict["target"] = target
        if snapshot is not UNSET:
            field_dict["snapshot"] = snapshot
        if conflict_paths is not UNSET:
            field_dict["conflict_paths"] = conflict_paths

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workspace_snapshot import WorkspaceSnapshot
        from ..models.worktree import Worktree

        d = dict(src_dict)
        merged = d.pop("merged", UNSET)

        _source = d.pop("source", UNSET)
        source: Worktree | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = Worktree.from_dict(_source)

        _target = d.pop("target", UNSET)
        target: Worktree | Unset
        if isinstance(_target, Unset):
            target = UNSET
        else:
            target = Worktree.from_dict(_target)

        _snapshot = d.pop("snapshot", UNSET)
        snapshot: WorkspaceSnapshot | Unset
        if isinstance(_snapshot, Unset):
            snapshot = UNSET
        else:
            snapshot = WorkspaceSnapshot.from_dict(_snapshot)

        conflict_paths = cast(list[str], d.pop("conflict_paths", UNSET))

        merge_worktree_response = cls(
            merged=merged,
            source=source,
            target=target,
            snapshot=snapshot,
            conflict_paths=conflict_paths,
        )

        merge_worktree_response.additional_properties = d
        return merge_worktree_response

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
