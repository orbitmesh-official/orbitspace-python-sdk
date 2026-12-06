from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_order_profile import TeamOrderProfile


T = TypeVar("T", bound="CreateTeamOrderRequest")


@_attrs_define
class CreateTeamOrderRequest:
    """
    Attributes:
        plan_id (str | Unset):
        listing_version (str | Unset):
        profile (TeamOrderProfile | Unset): Immutable requested profile; identifiers are allocated only at fulfillment.
        idempotency_key (str | Unset): Reuse for transport retries; a changed request requires a new key.
    """

    plan_id: str | Unset = UNSET
    listing_version: str | Unset = UNSET
    profile: TeamOrderProfile | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan_id = self.plan_id

        listing_version = self.listing_version

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if plan_id is not UNSET:
            field_dict["plan_id"] = plan_id
        if listing_version is not UNSET:
            field_dict["listing_version"] = listing_version
        if profile is not UNSET:
            field_dict["profile"] = profile
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_order_profile import TeamOrderProfile

        d = dict(src_dict)
        plan_id = d.pop("plan_id", UNSET)

        listing_version = d.pop("listing_version", UNSET)

        _profile = d.pop("profile", UNSET)
        profile: TeamOrderProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = TeamOrderProfile.from_dict(_profile)

        idempotency_key = d.pop("idempotency_key", UNSET)

        create_team_order_request = cls(
            plan_id=plan_id,
            listing_version=listing_version,
            profile=profile,
            idempotency_key=idempotency_key,
        )

        create_team_order_request.additional_properties = d
        return create_team_order_request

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
