from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.skill_package_file import SkillPackageFile


T = TypeVar("T", bound="PackageSkillBundleRequest")


@_attrs_define
class PackageSkillBundleRequest:
    """
    Attributes:
        name (str | Unset): Optional Registry namespace/name; final component must match SKILL.md.
        version (str | Unset):
        invocation_policy (str | Unset):
        files (list[SkillPackageFile] | Unset):
        license_expression (str | Unset):
        policy_scope_id (str | Unset):
    """

    name: str | Unset = UNSET
    version: str | Unset = UNSET
    invocation_policy: str | Unset = UNSET
    files: list[SkillPackageFile] | Unset = UNSET
    license_expression: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        version = self.version

        invocation_policy = self.invocation_policy

        files: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = []
            for files_item_data in self.files:
                files_item = files_item_data.to_dict()
                files.append(files_item)

        license_expression = self.license_expression

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version
        if invocation_policy is not UNSET:
            field_dict["invocation_policy"] = invocation_policy
        if files is not UNSET:
            field_dict["files"] = files
        if license_expression is not UNSET:
            field_dict["license_expression"] = license_expression
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_package_file import SkillPackageFile

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        invocation_policy = d.pop("invocation_policy", UNSET)

        _files = d.pop("files", UNSET)
        files: list[SkillPackageFile] | Unset = UNSET
        if _files is not UNSET:
            files = []
            for files_item_data in _files:
                files_item = SkillPackageFile.from_dict(files_item_data)

                files.append(files_item)

        license_expression = d.pop("license_expression", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        package_skill_bundle_request = cls(
            name=name,
            version=version,
            invocation_policy=invocation_policy,
            files=files,
            license_expression=license_expression,
            policy_scope_id=policy_scope_id,
        )

        package_skill_bundle_request.additional_properties = d
        return package_skill_bundle_request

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
