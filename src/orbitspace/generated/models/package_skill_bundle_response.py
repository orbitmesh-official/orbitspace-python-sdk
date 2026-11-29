from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PackageSkillBundleResponse")


@_attrs_define
class PackageSkillBundleResponse:
    """
    Attributes:
        bundle_json (str | Unset):
        reference (str | Unset):
        description (str | Unset):
        file_count (int | Unset):
        total_bytes (str | Unset):
    """

    bundle_json: str | Unset = UNSET
    reference: str | Unset = UNSET
    description: str | Unset = UNSET
    file_count: int | Unset = UNSET
    total_bytes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bundle_json = self.bundle_json

        reference = self.reference

        description = self.description

        file_count = self.file_count

        total_bytes = self.total_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bundle_json is not UNSET:
            field_dict["bundle_json"] = bundle_json
        if reference is not UNSET:
            field_dict["reference"] = reference
        if description is not UNSET:
            field_dict["description"] = description
        if file_count is not UNSET:
            field_dict["file_count"] = file_count
        if total_bytes is not UNSET:
            field_dict["total_bytes"] = total_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bundle_json = d.pop("bundle_json", UNSET)

        reference = d.pop("reference", UNSET)

        description = d.pop("description", UNSET)

        file_count = d.pop("file_count", UNSET)

        total_bytes = d.pop("total_bytes", UNSET)

        package_skill_bundle_response = cls(
            bundle_json=bundle_json,
            reference=reference,
            description=description,
            file_count=file_count,
            total_bytes=total_bytes,
        )

        package_skill_bundle_response.additional_properties = d
        return package_skill_bundle_response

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
