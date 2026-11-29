from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CancelDelegationRequest")


@_attrs_define
class CancelDelegationRequest:
    """
    Attributes:
        id (str | Unset):
        expected_child_task_state_version (str | Unset):
    """

    id: str | Unset = UNSET
    expected_child_task_state_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_child_task_state_version = self.expected_child_task_state_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_child_task_state_version is not UNSET:
            field_dict["expected_child_task_state_version"] = (
                expected_child_task_state_version
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_child_task_state_version = d.pop(
            "expected_child_task_state_version", UNSET
        )

        cancel_delegation_request = cls(
            id=id,
            expected_child_task_state_version=expected_child_task_state_version,
        )

        cancel_delegation_request.additional_properties = d
        return cancel_delegation_request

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
