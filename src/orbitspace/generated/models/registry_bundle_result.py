from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegistryBundleResult")


@_attrs_define
class RegistryBundleResult:
    """
    Attributes:
        schema_version (str | Unset):
        scope (str | Unset):
        resource_count (int | Unset):
        version_count (int | Unset):
        references (list[str] | Unset):
    """

    schema_version: str | Unset = UNSET
    scope: str | Unset = UNSET
    resource_count: int | Unset = UNSET
    version_count: int | Unset = UNSET
    references: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        scope = self.scope

        resource_count = self.resource_count

        version_count = self.version_count

        references: list[str] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = self.references

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if scope is not UNSET:
            field_dict["scope"] = scope
        if resource_count is not UNSET:
            field_dict["resource_count"] = resource_count
        if version_count is not UNSET:
            field_dict["version_count"] = version_count
        if references is not UNSET:
            field_dict["references"] = references

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema_version = d.pop("schema_version", UNSET)

        scope = d.pop("scope", UNSET)

        resource_count = d.pop("resource_count", UNSET)

        version_count = d.pop("version_count", UNSET)

        references = cast(list[str], d.pop("references", UNSET))

        registry_bundle_result = cls(
            schema_version=schema_version,
            scope=scope,
            resource_count=resource_count,
            version_count=version_count,
            references=references,
        )

        registry_bundle_result.additional_properties = d
        return registry_bundle_result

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
