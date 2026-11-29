from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetAutomationSourceStatusRequest")


@_attrs_define
class SetAutomationSourceStatusRequest:
    """
    Attributes:
        id (str | Unset):
        status (str | Unset):
        expected_state_version (str | Unset):
    """

    id: str | Unset = UNSET
    status: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status

        expected_state_version = self.expected_state_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        status = d.pop("status", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        set_automation_source_status_request = cls(
            id=id,
            status=status,
            expected_state_version=expected_state_version,
        )

        set_automation_source_status_request.additional_properties = d
        return set_automation_source_status_request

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
