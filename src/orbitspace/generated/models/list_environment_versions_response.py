from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_version import EnvironmentVersion


T = TypeVar("T", bound="ListEnvironmentVersionsResponse")


@_attrs_define
class ListEnvironmentVersionsResponse:
    """
    Attributes:
        versions (list[EnvironmentVersion] | Unset):
        next_page_token (str | Unset):
    """

    versions: list[EnvironmentVersion] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        versions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.versions, Unset):
            versions = []
            for versions_item_data in self.versions:
                versions_item = versions_item_data.to_dict()
                versions.append(versions_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if versions is not UNSET:
            field_dict["versions"] = versions
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_version import EnvironmentVersion

        d = dict(src_dict)
        _versions = d.pop("versions", UNSET)
        versions: list[EnvironmentVersion] | Unset = UNSET
        if _versions is not UNSET:
            versions = []
            for versions_item_data in _versions:
                versions_item = EnvironmentVersion.from_dict(versions_item_data)

                versions.append(versions_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_environment_versions_response = cls(
            versions=versions,
            next_page_token=next_page_token,
        )

        list_environment_versions_response.additional_properties = d
        return list_environment_versions_response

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
