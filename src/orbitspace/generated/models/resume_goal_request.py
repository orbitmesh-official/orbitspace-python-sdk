from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResumeGoalRequest")


@_attrs_define
class ResumeGoalRequest:
    """
    Attributes:
        id (str | Unset):
        expected_state_version (str | Unset):
        additional_iterations (int | Unset): Explicit additional iteration allowance; never resets consumed usage.
    """

    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    additional_iterations: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_state_version = self.expected_state_version

        additional_iterations = self.additional_iterations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if additional_iterations is not UNSET:
            field_dict["additional_iterations"] = additional_iterations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        additional_iterations = d.pop("additional_iterations", UNSET)

        resume_goal_request = cls(
            id=id,
            expected_state_version=expected_state_version,
            additional_iterations=additional_iterations,
        )

        resume_goal_request.additional_properties = d
        return resume_goal_request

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
