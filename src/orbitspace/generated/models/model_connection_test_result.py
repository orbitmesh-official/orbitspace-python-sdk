from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelConnectionTestResult")


@_attrs_define
class ModelConnectionTestResult:
    """
    Attributes:
        allocation_id (str | Unset):
        version_id (str | Unset):
        model (str | Unset):
        successful (bool | Unset):
        error_code (str | Unset):
        latency_ms (str | Unset):
        checked_at (datetime.datetime | Unset):
        credential_generation (str | Unset):
    """

    allocation_id: str | Unset = UNSET
    version_id: str | Unset = UNSET
    model: str | Unset = UNSET
    successful: bool | Unset = UNSET
    error_code: str | Unset = UNSET
    latency_ms: str | Unset = UNSET
    checked_at: datetime.datetime | Unset = UNSET
    credential_generation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allocation_id = self.allocation_id

        version_id = self.version_id

        model = self.model

        successful = self.successful

        error_code = self.error_code

        latency_ms = self.latency_ms

        checked_at: str | Unset = UNSET
        if not isinstance(self.checked_at, Unset):
            checked_at = self.checked_at.isoformat()

        credential_generation = self.credential_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allocation_id is not UNSET:
            field_dict["allocation_id"] = allocation_id
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if model is not UNSET:
            field_dict["model"] = model
        if successful is not UNSET:
            field_dict["successful"] = successful
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if latency_ms is not UNSET:
            field_dict["latency_ms"] = latency_ms
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at
        if credential_generation is not UNSET:
            field_dict["credential_generation"] = credential_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allocation_id = d.pop("allocation_id", UNSET)

        version_id = d.pop("version_id", UNSET)

        model = d.pop("model", UNSET)

        successful = d.pop("successful", UNSET)

        error_code = d.pop("error_code", UNSET)

        latency_ms = d.pop("latency_ms", UNSET)

        _checked_at = d.pop("checked_at", UNSET)
        checked_at: datetime.datetime | Unset
        if isinstance(_checked_at, Unset):
            checked_at = UNSET
        else:
            checked_at = isoparse(_checked_at)

        credential_generation = d.pop("credential_generation", UNSET)

        model_connection_test_result = cls(
            allocation_id=allocation_id,
            version_id=version_id,
            model=model,
            successful=successful,
            error_code=error_code,
            latency_ms=latency_ms,
            checked_at=checked_at,
            credential_generation=credential_generation,
        )

        model_connection_test_result.additional_properties = d
        return model_connection_test_result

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
