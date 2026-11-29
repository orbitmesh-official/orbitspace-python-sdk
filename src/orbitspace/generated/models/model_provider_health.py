from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelProviderHealth")


@_attrs_define
class ModelProviderHealth:
    """
    Attributes:
        registry_version_id (str | Unset):
        status (str | Unset):
        consecutive_successes (str | Unset):
        consecutive_failures (str | Unset):
        latency_ms (str | Unset):
        error_code (str | Unset):
        error_message (str | Unset):
        observed_by (str | Unset):
        last_checked_at (datetime.datetime | Unset):
        last_success_at (datetime.datetime | Unset):
        last_failure_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    registry_version_id: str | Unset = UNSET
    status: str | Unset = UNSET
    consecutive_successes: str | Unset = UNSET
    consecutive_failures: str | Unset = UNSET
    latency_ms: str | Unset = UNSET
    error_code: str | Unset = UNSET
    error_message: str | Unset = UNSET
    observed_by: str | Unset = UNSET
    last_checked_at: datetime.datetime | Unset = UNSET
    last_success_at: datetime.datetime | Unset = UNSET
    last_failure_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_version_id = self.registry_version_id

        status = self.status

        consecutive_successes = self.consecutive_successes

        consecutive_failures = self.consecutive_failures

        latency_ms = self.latency_ms

        error_code = self.error_code

        error_message = self.error_message

        observed_by = self.observed_by

        last_checked_at: str | Unset = UNSET
        if not isinstance(self.last_checked_at, Unset):
            last_checked_at = self.last_checked_at.isoformat()

        last_success_at: str | Unset = UNSET
        if not isinstance(self.last_success_at, Unset):
            last_success_at = self.last_success_at.isoformat()

        last_failure_at: str | Unset = UNSET
        if not isinstance(self.last_failure_at, Unset):
            last_failure_at = self.last_failure_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if status is not UNSET:
            field_dict["status"] = status
        if consecutive_successes is not UNSET:
            field_dict["consecutive_successes"] = consecutive_successes
        if consecutive_failures is not UNSET:
            field_dict["consecutive_failures"] = consecutive_failures
        if latency_ms is not UNSET:
            field_dict["latency_ms"] = latency_ms
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if observed_by is not UNSET:
            field_dict["observed_by"] = observed_by
        if last_checked_at is not UNSET:
            field_dict["last_checked_at"] = last_checked_at
        if last_success_at is not UNSET:
            field_dict["last_success_at"] = last_success_at
        if last_failure_at is not UNSET:
            field_dict["last_failure_at"] = last_failure_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_version_id = d.pop("registry_version_id", UNSET)

        status = d.pop("status", UNSET)

        consecutive_successes = d.pop("consecutive_successes", UNSET)

        consecutive_failures = d.pop("consecutive_failures", UNSET)

        latency_ms = d.pop("latency_ms", UNSET)

        error_code = d.pop("error_code", UNSET)

        error_message = d.pop("error_message", UNSET)

        observed_by = d.pop("observed_by", UNSET)

        _last_checked_at = d.pop("last_checked_at", UNSET)
        last_checked_at: datetime.datetime | Unset
        if isinstance(_last_checked_at, Unset):
            last_checked_at = UNSET
        else:
            last_checked_at = isoparse(_last_checked_at)

        _last_success_at = d.pop("last_success_at", UNSET)
        last_success_at: datetime.datetime | Unset
        if isinstance(_last_success_at, Unset):
            last_success_at = UNSET
        else:
            last_success_at = isoparse(_last_success_at)

        _last_failure_at = d.pop("last_failure_at", UNSET)
        last_failure_at: datetime.datetime | Unset
        if isinstance(_last_failure_at, Unset):
            last_failure_at = UNSET
        else:
            last_failure_at = isoparse(_last_failure_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        model_provider_health = cls(
            registry_version_id=registry_version_id,
            status=status,
            consecutive_successes=consecutive_successes,
            consecutive_failures=consecutive_failures,
            latency_ms=latency_ms,
            error_code=error_code,
            error_message=error_message,
            observed_by=observed_by,
            last_checked_at=last_checked_at,
            last_success_at=last_success_at,
            last_failure_at=last_failure_at,
            updated_at=updated_at,
        )

        model_provider_health.additional_properties = d
        return model_provider_health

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
