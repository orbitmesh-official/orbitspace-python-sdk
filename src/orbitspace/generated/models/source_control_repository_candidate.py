from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceControlRepositoryCandidate")


@_attrs_define
class SourceControlRepositoryCandidate:
    """
    Attributes:
        id (str | Unset):
        full_name (str | Unset):
        clone_url (str | Unset):
        default_branch (str | Unset):
        private (bool | Unset):
    """

    id: str | Unset = UNSET
    full_name: str | Unset = UNSET
    clone_url: str | Unset = UNSET
    default_branch: str | Unset = UNSET
    private: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        full_name = self.full_name

        clone_url = self.clone_url

        default_branch = self.default_branch

        private = self.private

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if clone_url is not UNSET:
            field_dict["clone_url"] = clone_url
        if default_branch is not UNSET:
            field_dict["default_branch"] = default_branch
        if private is not UNSET:
            field_dict["private"] = private

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        full_name = d.pop("full_name", UNSET)

        clone_url = d.pop("clone_url", UNSET)

        default_branch = d.pop("default_branch", UNSET)

        private = d.pop("private", UNSET)

        source_control_repository_candidate = cls(
            id=id,
            full_name=full_name,
            clone_url=clone_url,
            default_branch=default_branch,
            private=private,
        )

        source_control_repository_candidate.additional_properties = d
        return source_control_repository_candidate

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
