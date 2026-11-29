from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateWorktreeRequest")


@_attrs_define
class CreateWorktreeRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        key (str | Unset):
        name (str | Unset):
        base_worktree_id (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    key: str | Unset = UNSET
    name: str | Unset = UNSET
    base_worktree_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        key = self.key

        name = self.name

        base_worktree_id = self.base_worktree_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if base_worktree_id is not UNSET:
            field_dict["base_worktree_id"] = base_worktree_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        base_worktree_id = d.pop("base_worktree_id", UNSET)

        create_worktree_request = cls(
            workspace_id=workspace_id,
            key=key,
            name=name,
            base_worktree_id=base_worktree_id,
        )

        create_worktree_request.additional_properties = d
        return create_worktree_request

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
