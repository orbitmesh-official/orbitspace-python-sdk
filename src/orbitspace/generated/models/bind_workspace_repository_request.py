from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BindWorkspaceRepositoryRequest")


@_attrs_define
class BindWorkspaceRepositoryRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        repository_grant_id (str | Unset):
        key (str | Unset):
        mount_path (str | Unset):
        ref (str | Unset):
        primary (bool | Unset):
        access_mode (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    repository_grant_id: str | Unset = UNSET
    key: str | Unset = UNSET
    mount_path: str | Unset = UNSET
    ref: str | Unset = UNSET
    primary: bool | Unset = UNSET
    access_mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        repository_grant_id = self.repository_grant_id

        key = self.key

        mount_path = self.mount_path

        ref = self.ref

        primary = self.primary

        access_mode = self.access_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if repository_grant_id is not UNSET:
            field_dict["repository_grant_id"] = repository_grant_id
        if key is not UNSET:
            field_dict["key"] = key
        if mount_path is not UNSET:
            field_dict["mount_path"] = mount_path
        if ref is not UNSET:
            field_dict["ref"] = ref
        if primary is not UNSET:
            field_dict["primary"] = primary
        if access_mode is not UNSET:
            field_dict["access_mode"] = access_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        repository_grant_id = d.pop("repository_grant_id", UNSET)

        key = d.pop("key", UNSET)

        mount_path = d.pop("mount_path", UNSET)

        ref = d.pop("ref", UNSET)

        primary = d.pop("primary", UNSET)

        access_mode = d.pop("access_mode", UNSET)

        bind_workspace_repository_request = cls(
            workspace_id=workspace_id,
            repository_grant_id=repository_grant_id,
            key=key,
            mount_path=mount_path,
            ref=ref,
            primary=primary,
            access_mode=access_mode,
        )

        bind_workspace_repository_request.additional_properties = d
        return bind_workspace_repository_request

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
