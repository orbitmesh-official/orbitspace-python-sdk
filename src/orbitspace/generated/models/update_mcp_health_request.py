from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMCPHealthRequest")


@_attrs_define
class UpdateMCPHealthRequest:
    """
    Attributes:
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        enabled (bool | Unset):
        interval_seconds (int | Unset):
        expected_generation (str | Unset):
    """

    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    expected_generation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        enabled = self.enabled

        interval_seconds = self.interval_seconds

        expected_generation = self.expected_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if interval_seconds is not UNSET:
            field_dict["interval_seconds"] = interval_seconds
        if expected_generation is not UNSET:
            field_dict["expected_generation"] = expected_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        enabled = d.pop("enabled", UNSET)

        interval_seconds = d.pop("interval_seconds", UNSET)

        expected_generation = d.pop("expected_generation", UNSET)

        update_mcp_health_request = cls(
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            enabled=enabled,
            interval_seconds=interval_seconds,
            expected_generation=expected_generation,
        )

        update_mcp_health_request.additional_properties = d
        return update_mcp_health_request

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
