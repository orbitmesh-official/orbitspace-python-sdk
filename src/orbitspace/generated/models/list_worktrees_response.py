from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.worktree import Worktree


T = TypeVar("T", bound="ListWorktreesResponse")


@_attrs_define
class ListWorktreesResponse:
    """
    Attributes:
        worktrees (list[Worktree] | Unset):
    """

    worktrees: list[Worktree] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        worktrees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.worktrees, Unset):
            worktrees = []
            for worktrees_item_data in self.worktrees:
                worktrees_item = worktrees_item_data.to_dict()
                worktrees.append(worktrees_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if worktrees is not UNSET:
            field_dict["worktrees"] = worktrees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.worktree import Worktree

        d = dict(src_dict)
        _worktrees = d.pop("worktrees", UNSET)
        worktrees: list[Worktree] | Unset = UNSET
        if _worktrees is not UNSET:
            worktrees = []
            for worktrees_item_data in _worktrees:
                worktrees_item = Worktree.from_dict(worktrees_item_data)

                worktrees.append(worktrees_item)

        list_worktrees_response = cls(
            worktrees=worktrees,
        )

        list_worktrees_response.additional_properties = d
        return list_worktrees_response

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
