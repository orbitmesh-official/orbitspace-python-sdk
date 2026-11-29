from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MergeWorktreeRequest")


@_attrs_define
class MergeWorktreeRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        source_worktree_id (str | Unset):
        target_worktree_id (str | Unset):
        expected_source_state_version (str | Unset):
        expected_target_state_version (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    source_worktree_id: str | Unset = UNSET
    target_worktree_id: str | Unset = UNSET
    expected_source_state_version: str | Unset = UNSET
    expected_target_state_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        source_worktree_id = self.source_worktree_id

        target_worktree_id = self.target_worktree_id

        expected_source_state_version = self.expected_source_state_version

        expected_target_state_version = self.expected_target_state_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if source_worktree_id is not UNSET:
            field_dict["source_worktree_id"] = source_worktree_id
        if target_worktree_id is not UNSET:
            field_dict["target_worktree_id"] = target_worktree_id
        if expected_source_state_version is not UNSET:
            field_dict["expected_source_state_version"] = expected_source_state_version
        if expected_target_state_version is not UNSET:
            field_dict["expected_target_state_version"] = expected_target_state_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        source_worktree_id = d.pop("source_worktree_id", UNSET)

        target_worktree_id = d.pop("target_worktree_id", UNSET)

        expected_source_state_version = d.pop("expected_source_state_version", UNSET)

        expected_target_state_version = d.pop("expected_target_state_version", UNSET)

        merge_worktree_request = cls(
            workspace_id=workspace_id,
            source_worktree_id=source_worktree_id,
            target_worktree_id=target_worktree_id,
            expected_source_state_version=expected_source_state_version,
            expected_target_state_version=expected_target_state_version,
        )

        merge_worktree_request.additional_properties = d
        return merge_worktree_request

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
