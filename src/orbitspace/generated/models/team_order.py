from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_order_profile import TeamOrderProfile


T = TypeVar("T", bound="TeamOrder")


@_attrs_define
class TeamOrder:
    """Pending requests grant no tenant access. Fulfilled requests include tenant_id.

    Attributes:
        id (str | Unset):
        identity_id (str | Unset):
        applicant_name (str | Unset):
        plan_id (str | Unset):
        plan_key (str | Unset):
        plan_name (str | Unset):
        plan_version (str | Unset):
        listing_version (str | Unset):
        activation_mode (str | Unset):
        profile (TeamOrderProfile | Unset): Immutable requested profile; identifiers are allocated only at fulfillment.
        status (str | Unset): pending, fulfilled, rejected or cancelled.
        tenant_id (str | Unset):
        version (str | Unset):
        decision_reason (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    identity_id: str | Unset = UNSET
    applicant_name: str | Unset = UNSET
    plan_id: str | Unset = UNSET
    plan_key: str | Unset = UNSET
    plan_name: str | Unset = UNSET
    plan_version: str | Unset = UNSET
    listing_version: str | Unset = UNSET
    activation_mode: str | Unset = UNSET
    profile: TeamOrderProfile | Unset = UNSET
    status: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    version: str | Unset = UNSET
    decision_reason: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        identity_id = self.identity_id

        applicant_name = self.applicant_name

        plan_id = self.plan_id

        plan_key = self.plan_key

        plan_name = self.plan_name

        plan_version = self.plan_version

        listing_version = self.listing_version

        activation_mode = self.activation_mode

        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        status = self.status

        tenant_id = self.tenant_id

        version = self.version

        decision_reason = self.decision_reason

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if applicant_name is not UNSET:
            field_dict["applicant_name"] = applicant_name
        if plan_id is not UNSET:
            field_dict["plan_id"] = plan_id
        if plan_key is not UNSET:
            field_dict["plan_key"] = plan_key
        if plan_name is not UNSET:
            field_dict["plan_name"] = plan_name
        if plan_version is not UNSET:
            field_dict["plan_version"] = plan_version
        if listing_version is not UNSET:
            field_dict["listing_version"] = listing_version
        if activation_mode is not UNSET:
            field_dict["activation_mode"] = activation_mode
        if profile is not UNSET:
            field_dict["profile"] = profile
        if status is not UNSET:
            field_dict["status"] = status
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if version is not UNSET:
            field_dict["version"] = version
        if decision_reason is not UNSET:
            field_dict["decision_reason"] = decision_reason
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_order_profile import TeamOrderProfile

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        identity_id = d.pop("identity_id", UNSET)

        applicant_name = d.pop("applicant_name", UNSET)

        plan_id = d.pop("plan_id", UNSET)

        plan_key = d.pop("plan_key", UNSET)

        plan_name = d.pop("plan_name", UNSET)

        plan_version = d.pop("plan_version", UNSET)

        listing_version = d.pop("listing_version", UNSET)

        activation_mode = d.pop("activation_mode", UNSET)

        _profile = d.pop("profile", UNSET)
        profile: TeamOrderProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = TeamOrderProfile.from_dict(_profile)

        status = d.pop("status", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        version = d.pop("version", UNSET)

        decision_reason = d.pop("decision_reason", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        team_order = cls(
            id=id,
            identity_id=identity_id,
            applicant_name=applicant_name,
            plan_id=plan_id,
            plan_key=plan_key,
            plan_name=plan_name,
            plan_version=plan_version,
            listing_version=listing_version,
            activation_mode=activation_mode,
            profile=profile,
            status=status,
            tenant_id=tenant_id,
            version=version,
            decision_reason=decision_reason,
            created_at=created_at,
            updated_at=updated_at,
        )

        team_order.additional_properties = d
        return team_order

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
