from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceSnapshotPolicy")


@_attrs_define
class WorkspaceSnapshotPolicy:
    """
    Attributes:
        exclude_names (list[str] | Unset): Directory or file names excluded at every Workspace depth. Use this for
             reconstructible caches such as target or a domain-specific build cache.
        exclude_paths (list[str] | Unset): Workspace-relative file or directory subtrees excluded from snapshots.
    """

    exclude_names: list[str] | Unset = UNSET
    exclude_paths: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exclude_names: list[str] | Unset = UNSET
        if not isinstance(self.exclude_names, Unset):
            exclude_names = self.exclude_names

        exclude_paths: list[str] | Unset = UNSET
        if not isinstance(self.exclude_paths, Unset):
            exclude_paths = self.exclude_paths

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exclude_names is not UNSET:
            field_dict["exclude_names"] = exclude_names
        if exclude_paths is not UNSET:
            field_dict["exclude_paths"] = exclude_paths

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exclude_names = cast(list[str], d.pop("exclude_names", UNSET))

        exclude_paths = cast(list[str], d.pop("exclude_paths", UNSET))

        workspace_snapshot_policy = cls(
            exclude_names=exclude_names,
            exclude_paths=exclude_paths,
        )

        workspace_snapshot_policy.additional_properties = d
        return workspace_snapshot_policy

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
