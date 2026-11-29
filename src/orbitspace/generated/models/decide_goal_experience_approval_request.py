from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DecideGoalExperienceApprovalRequest")


@_attrs_define
class DecideGoalExperienceApprovalRequest:
    """
    Attributes:
        id (str | Unset):
        approval_id (str | Unset):
        approve (bool | Unset):
    """

    id: str | Unset = UNSET
    approval_id: str | Unset = UNSET
    approve: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        approval_id = self.approval_id

        approve = self.approve

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if approval_id is not UNSET:
            field_dict["approval_id"] = approval_id
        if approve is not UNSET:
            field_dict["approve"] = approve

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        approval_id = d.pop("approval_id", UNSET)

        approve = d.pop("approve", UNSET)

        decide_goal_experience_approval_request = cls(
            id=id,
            approval_id=approval_id,
            approve=approve,
        )

        decide_goal_experience_approval_request.additional_properties = d
        return decide_goal_experience_approval_request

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
