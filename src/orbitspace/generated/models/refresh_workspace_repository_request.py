from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RefreshWorkspaceRepositoryRequest")


@_attrs_define
class RefreshWorkspaceRepositoryRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        id (str | Unset):
        ref (str | Unset):
        expected_state_version (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    id: str | Unset = UNSET
    ref: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        id = self.id

        ref = self.ref

        expected_state_version = self.expected_state_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if id is not UNSET:
            field_dict["id"] = id
        if ref is not UNSET:
            field_dict["ref"] = ref
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        id = d.pop("id", UNSET)

        ref = d.pop("ref", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        refresh_workspace_repository_request = cls(
            workspace_id=workspace_id,
            id=id,
            ref=ref,
            expected_state_version=expected_state_version,
        )

        refresh_workspace_repository_request.additional_properties = d
        return refresh_workspace_repository_request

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
