from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.release import Release


T = TypeVar("T", bound="ListWorkspaceDeploymentTargetsResponse")


@_attrs_define
class ListWorkspaceDeploymentTargetsResponse:
    """
    Attributes:
        releases (list[Release] | Unset): Latest known healthy Releases, one per deployment key. Runtime rechecks
             the selected Release before any production mutation.
    """

    releases: list[Release] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        releases: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.releases, Unset):
            releases = []
            for releases_item_data in self.releases:
                releases_item = releases_item_data.to_dict()
                releases.append(releases_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if releases is not UNSET:
            field_dict["releases"] = releases

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.release import Release

        d = dict(src_dict)
        _releases = d.pop("releases", UNSET)
        releases: list[Release] | Unset = UNSET
        if _releases is not UNSET:
            releases = []
            for releases_item_data in _releases:
                releases_item = Release.from_dict(releases_item_data)

                releases.append(releases_item)

        list_workspace_deployment_targets_response = cls(
            releases=releases,
        )

        list_workspace_deployment_targets_response.additional_properties = d
        return list_workspace_deployment_targets_response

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
