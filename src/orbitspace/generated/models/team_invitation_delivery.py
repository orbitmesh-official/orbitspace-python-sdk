from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_invitation import TeamInvitation


T = TypeVar("T", bound="TeamInvitationDelivery")


@_attrs_define
class TeamInvitationDelivery:
    """
    Attributes:
        invitation (TeamInvitation | Unset):
        invitation_token (str | Unset):
    """

    invitation: TeamInvitation | Unset = UNSET
    invitation_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invitation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invitation, Unset):
            invitation = self.invitation.to_dict()

        invitation_token = self.invitation_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invitation is not UNSET:
            field_dict["invitation"] = invitation
        if invitation_token is not UNSET:
            field_dict["invitation_token"] = invitation_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_invitation import TeamInvitation

        d = dict(src_dict)
        _invitation = d.pop("invitation", UNSET)
        invitation: TeamInvitation | Unset
        if isinstance(_invitation, Unset):
            invitation = UNSET
        else:
            invitation = TeamInvitation.from_dict(_invitation)

        invitation_token = d.pop("invitation_token", UNSET)

        team_invitation_delivery = cls(
            invitation=invitation,
            invitation_token=invitation_token,
        )

        team_invitation_delivery.additional_properties = d
        return team_invitation_delivery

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
