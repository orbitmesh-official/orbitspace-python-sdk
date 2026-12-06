from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_creation_plan_limits import TeamCreationPlanLimits
    from ..models.team_ownership_allowance import TeamOwnershipAllowance


T = TypeVar("T", bound="TeamCreationPlan")


@_attrs_define
class TeamCreationPlan:
    """An active user can inspect this projection before creating their first team.
    Audit reasons, platform actors and hidden listings are never included.

       Attributes:
           plan_id (str | Unset):
           plan_key (str | Unset):
           plan_name (str | Unset):
           plan_version (str | Unset):
           listing_version (str | Unset):
           display_order (int | Unset):
           is_default (bool | Unset):
           orderable (bool | Unset):
           eligible (bool | Unset):
           unavailable_reason (str | Unset): ordering_disabled or owner_limit_reached; empty when eligible.
           limits (TeamCreationPlanLimits | Unset):
           ownership (list[TeamOwnershipAllowance] | Unset):
           activation_mode (str | Unset):
    """

    plan_id: str | Unset = UNSET
    plan_key: str | Unset = UNSET
    plan_name: str | Unset = UNSET
    plan_version: str | Unset = UNSET
    listing_version: str | Unset = UNSET
    display_order: int | Unset = UNSET
    is_default: bool | Unset = UNSET
    orderable: bool | Unset = UNSET
    eligible: bool | Unset = UNSET
    unavailable_reason: str | Unset = UNSET
    limits: TeamCreationPlanLimits | Unset = UNSET
    ownership: list[TeamOwnershipAllowance] | Unset = UNSET
    activation_mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan_id = self.plan_id

        plan_key = self.plan_key

        plan_name = self.plan_name

        plan_version = self.plan_version

        listing_version = self.listing_version

        display_order = self.display_order

        is_default = self.is_default

        orderable = self.orderable

        eligible = self.eligible

        unavailable_reason = self.unavailable_reason

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        ownership: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ownership, Unset):
            ownership = []
            for ownership_item_data in self.ownership:
                ownership_item = ownership_item_data.to_dict()
                ownership.append(ownership_item)

        activation_mode = self.activation_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if display_order is not UNSET:
            field_dict["display_order"] = display_order
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if orderable is not UNSET:
            field_dict["orderable"] = orderable
        if eligible is not UNSET:
            field_dict["eligible"] = eligible
        if unavailable_reason is not UNSET:
            field_dict["unavailable_reason"] = unavailable_reason
        if limits is not UNSET:
            field_dict["limits"] = limits
        if ownership is not UNSET:
            field_dict["ownership"] = ownership
        if activation_mode is not UNSET:
            field_dict["activation_mode"] = activation_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_creation_plan_limits import TeamCreationPlanLimits
        from ..models.team_ownership_allowance import TeamOwnershipAllowance

        d = dict(src_dict)
        plan_id = d.pop("plan_id", UNSET)

        plan_key = d.pop("plan_key", UNSET)

        plan_name = d.pop("plan_name", UNSET)

        plan_version = d.pop("plan_version", UNSET)

        listing_version = d.pop("listing_version", UNSET)

        display_order = d.pop("display_order", UNSET)

        is_default = d.pop("is_default", UNSET)

        orderable = d.pop("orderable", UNSET)

        eligible = d.pop("eligible", UNSET)

        unavailable_reason = d.pop("unavailable_reason", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: TeamCreationPlanLimits | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = TeamCreationPlanLimits.from_dict(_limits)

        _ownership = d.pop("ownership", UNSET)
        ownership: list[TeamOwnershipAllowance] | Unset = UNSET
        if _ownership is not UNSET:
            ownership = []
            for ownership_item_data in _ownership:
                ownership_item = TeamOwnershipAllowance.from_dict(ownership_item_data)

                ownership.append(ownership_item)

        activation_mode = d.pop("activation_mode", UNSET)

        team_creation_plan = cls(
            plan_id=plan_id,
            plan_key=plan_key,
            plan_name=plan_name,
            plan_version=plan_version,
            listing_version=listing_version,
            display_order=display_order,
            is_default=is_default,
            orderable=orderable,
            eligible=eligible,
            unavailable_reason=unavailable_reason,
            limits=limits,
            ownership=ownership,
            activation_mode=activation_mode,
        )

        team_creation_plan.additional_properties = d
        return team_creation_plan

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
