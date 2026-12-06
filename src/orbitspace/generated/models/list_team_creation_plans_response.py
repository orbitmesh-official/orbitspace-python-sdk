from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_team_creation_plans_response_dimensions import (
        ListTeamCreationPlansResponseDimensions,
    )
    from ..models.team_creation_plan import TeamCreationPlan


T = TypeVar("T", bound="ListTeamCreationPlansResponse")


@_attrs_define
class ListTeamCreationPlansResponse:
    """
    Attributes:
        plans (list[TeamCreationPlan] | Unset):
        dimensions (ListTeamCreationPlansResponseDimensions | Unset):
    """

    plans: list[TeamCreationPlan] | Unset = UNSET
    dimensions: ListTeamCreationPlansResponseDimensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plans: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plans, Unset):
            plans = []
            for plans_item_data in self.plans:
                plans_item = plans_item_data.to_dict()
                plans.append(plans_item)

        dimensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dimensions, Unset):
            dimensions = self.dimensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if plans is not UNSET:
            field_dict["plans"] = plans
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_team_creation_plans_response_dimensions import (
            ListTeamCreationPlansResponseDimensions,
        )
        from ..models.team_creation_plan import TeamCreationPlan

        d = dict(src_dict)
        _plans = d.pop("plans", UNSET)
        plans: list[TeamCreationPlan] | Unset = UNSET
        if _plans is not UNSET:
            plans = []
            for plans_item_data in _plans:
                plans_item = TeamCreationPlan.from_dict(plans_item_data)

                plans.append(plans_item)

        _dimensions = d.pop("dimensions", UNSET)
        dimensions: ListTeamCreationPlansResponseDimensions | Unset
        if isinstance(_dimensions, Unset):
            dimensions = UNSET
        else:
            dimensions = ListTeamCreationPlansResponseDimensions.from_dict(_dimensions)

        list_team_creation_plans_response = cls(
            plans=plans,
            dimensions=dimensions,
        )

        list_team_creation_plans_response.additional_properties = d
        return list_team_creation_plans_response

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
