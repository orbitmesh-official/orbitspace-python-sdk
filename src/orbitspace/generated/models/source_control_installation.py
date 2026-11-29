from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_control_installation_permissions import (
        SourceControlInstallationPermissions,
    )


T = TypeVar("T", bound="SourceControlInstallation")


@_attrs_define
class SourceControlInstallation:
    """
    Attributes:
        app_id (str | Unset):
        installation_id (str | Unset):
        account_id (str | Unset):
        account_login (str | Unset):
        account_type (str | Unset):
        repository_selection (str | Unset):
        permissions (SourceControlInstallationPermissions | Unset):
    """

    app_id: str | Unset = UNSET
    installation_id: str | Unset = UNSET
    account_id: str | Unset = UNSET
    account_login: str | Unset = UNSET
    account_type: str | Unset = UNSET
    repository_selection: str | Unset = UNSET
    permissions: SourceControlInstallationPermissions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        installation_id = self.installation_id

        account_id = self.account_id

        account_login = self.account_login

        account_type = self.account_type

        repository_selection = self.repository_selection

        permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if installation_id is not UNSET:
            field_dict["installation_id"] = installation_id
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if account_login is not UNSET:
            field_dict["account_login"] = account_login
        if account_type is not UNSET:
            field_dict["account_type"] = account_type
        if repository_selection is not UNSET:
            field_dict["repository_selection"] = repository_selection
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_control_installation_permissions import (
            SourceControlInstallationPermissions,
        )

        d = dict(src_dict)
        app_id = d.pop("app_id", UNSET)

        installation_id = d.pop("installation_id", UNSET)

        account_id = d.pop("account_id", UNSET)

        account_login = d.pop("account_login", UNSET)

        account_type = d.pop("account_type", UNSET)

        repository_selection = d.pop("repository_selection", UNSET)

        _permissions = d.pop("permissions", UNSET)
        permissions: SourceControlInstallationPermissions | Unset
        if isinstance(_permissions, Unset):
            permissions = UNSET
        else:
            permissions = SourceControlInstallationPermissions.from_dict(_permissions)

        source_control_installation = cls(
            app_id=app_id,
            installation_id=installation_id,
            account_id=account_id,
            account_login=account_login,
            account_type=account_type,
            repository_selection=repository_selection,
            permissions=permissions,
        )

        source_control_installation.additional_properties = d
        return source_control_installation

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
