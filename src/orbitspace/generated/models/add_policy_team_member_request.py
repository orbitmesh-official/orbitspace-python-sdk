from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddPolicyTeamMemberRequest")


@_attrs_define
class AddPolicyTeamMemberRequest:
    """
    Attributes:
        team_scope_id (str | Unset):
        identity_id (str | Unset):
    """

    team_scope_id: str | Unset = UNSET
    identity_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        team_scope_id = self.team_scope_id

        identity_id = self.identity_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if team_scope_id is not UNSET:
            field_dict["team_scope_id"] = team_scope_id
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        team_scope_id = d.pop("team_scope_id", UNSET)

        identity_id = d.pop("identity_id", UNSET)

        add_policy_team_member_request = cls(
            team_scope_id=team_scope_id,
            identity_id=identity_id,
        )

        add_policy_team_member_request.additional_properties = d
        return add_policy_team_member_request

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
