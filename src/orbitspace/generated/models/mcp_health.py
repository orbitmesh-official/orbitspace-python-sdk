from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="MCPHealth")


@_attrs_define
class MCPHealth:
    """Monitoring is an explicit mutable operational policy over one immutable
    connection revision. It never changes an Environment's pinned tool catalog.

       Attributes:
           registry_resource_id (str | Unset):
           registry_version_id (str | Unset):
           enabled (bool | Unset):
           interval_seconds (int | Unset):
           generation (str | Unset):
           status (str | Unset):
           consecutive_failures (str | Unset):
           discovery_id (str | Unset):
           last_checked_at (datetime.datetime | Unset):
           last_successful_at (datetime.datetime | Unset):
           next_check_at (datetime.datetime | Unset):
           error_code (str | Unset):
           updated_at (datetime.datetime | Unset):
    """

    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    generation: str | Unset = UNSET
    status: str | Unset = UNSET
    consecutive_failures: str | Unset = UNSET
    discovery_id: str | Unset = UNSET
    last_checked_at: datetime.datetime | Unset = UNSET
    last_successful_at: datetime.datetime | Unset = UNSET
    next_check_at: datetime.datetime | Unset = UNSET
    error_code: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        enabled = self.enabled

        interval_seconds = self.interval_seconds

        generation = self.generation

        status = self.status

        consecutive_failures = self.consecutive_failures

        discovery_id = self.discovery_id

        last_checked_at: str | Unset = UNSET
        if not isinstance(self.last_checked_at, Unset):
            last_checked_at = self.last_checked_at.isoformat()

        last_successful_at: str | Unset = UNSET
        if not isinstance(self.last_successful_at, Unset):
            last_successful_at = self.last_successful_at.isoformat()

        next_check_at: str | Unset = UNSET
        if not isinstance(self.next_check_at, Unset):
            next_check_at = self.next_check_at.isoformat()

        error_code = self.error_code

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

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
        if generation is not UNSET:
            field_dict["generation"] = generation
        if status is not UNSET:
            field_dict["status"] = status
        if consecutive_failures is not UNSET:
            field_dict["consecutive_failures"] = consecutive_failures
        if discovery_id is not UNSET:
            field_dict["discovery_id"] = discovery_id
        if last_checked_at is not UNSET:
            field_dict["last_checked_at"] = last_checked_at
        if last_successful_at is not UNSET:
            field_dict["last_successful_at"] = last_successful_at
        if next_check_at is not UNSET:
            field_dict["next_check_at"] = next_check_at
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        enabled = d.pop("enabled", UNSET)

        interval_seconds = d.pop("interval_seconds", UNSET)

        generation = d.pop("generation", UNSET)

        status = d.pop("status", UNSET)

        consecutive_failures = d.pop("consecutive_failures", UNSET)

        discovery_id = d.pop("discovery_id", UNSET)

        _last_checked_at = d.pop("last_checked_at", UNSET)
        last_checked_at: datetime.datetime | Unset
        if isinstance(_last_checked_at, Unset):
            last_checked_at = UNSET
        else:
            last_checked_at = isoparse(_last_checked_at)

        _last_successful_at = d.pop("last_successful_at", UNSET)
        last_successful_at: datetime.datetime | Unset
        if isinstance(_last_successful_at, Unset):
            last_successful_at = UNSET
        else:
            last_successful_at = isoparse(_last_successful_at)

        _next_check_at = d.pop("next_check_at", UNSET)
        next_check_at: datetime.datetime | Unset
        if isinstance(_next_check_at, Unset):
            next_check_at = UNSET
        else:
            next_check_at = isoparse(_next_check_at)

        error_code = d.pop("error_code", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        mcp_health = cls(
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            enabled=enabled,
            interval_seconds=interval_seconds,
            generation=generation,
            status=status,
            consecutive_failures=consecutive_failures,
            discovery_id=discovery_id,
            last_checked_at=last_checked_at,
            last_successful_at=last_successful_at,
            next_check_at=next_check_at,
            error_code=error_code,
            updated_at=updated_at,
        )

        mcp_health.additional_properties = d
        return mcp_health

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
