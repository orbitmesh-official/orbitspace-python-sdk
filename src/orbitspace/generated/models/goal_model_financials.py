from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_charge_spending import ModelChargeSpending
    from ..models.model_financial_task_total import ModelFinancialTaskTotal


T = TypeVar("T", bound="GoalModelFinancials")


@_attrs_define
class GoalModelFinancials:
    """Lifetime charges for all Goal Tasks, phases, descendants and Run attempts.

    Attributes:
        goal_id (str | Unset):
        tenant_id (str | Unset):
        totals (list[ModelFinancialTaskTotal] | Unset):
        budget_spending (ModelChargeSpending | Unset): Exact money and unsettled exposure shared by tenant/application
            quotas.
             A nil legacy quota limit means unlimited; an unknown available amount never
             becomes a zero balance. Monetary sums do not have an int64 aggregate ceiling.
    """

    goal_id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    totals: list[ModelFinancialTaskTotal] | Unset = UNSET
    budget_spending: ModelChargeSpending | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        goal_id = self.goal_id

        tenant_id = self.tenant_id

        totals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = []
            for totals_item_data in self.totals:
                totals_item = totals_item_data.to_dict()
                totals.append(totals_item)

        budget_spending: dict[str, Any] | Unset = UNSET
        if not isinstance(self.budget_spending, Unset):
            budget_spending = self.budget_spending.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if totals is not UNSET:
            field_dict["totals"] = totals
        if budget_spending is not UNSET:
            field_dict["budget_spending"] = budget_spending

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_charge_spending import ModelChargeSpending
        from ..models.model_financial_task_total import ModelFinancialTaskTotal

        d = dict(src_dict)
        goal_id = d.pop("goal_id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        _totals = d.pop("totals", UNSET)
        totals: list[ModelFinancialTaskTotal] | Unset = UNSET
        if _totals is not UNSET:
            totals = []
            for totals_item_data in _totals:
                totals_item = ModelFinancialTaskTotal.from_dict(totals_item_data)

                totals.append(totals_item)

        _budget_spending = d.pop("budget_spending", UNSET)
        budget_spending: ModelChargeSpending | Unset
        if isinstance(_budget_spending, Unset):
            budget_spending = UNSET
        else:
            budget_spending = ModelChargeSpending.from_dict(_budget_spending)

        goal_model_financials = cls(
            goal_id=goal_id,
            tenant_id=tenant_id,
            totals=totals,
            budget_spending=budget_spending,
        )

        goal_model_financials.additional_properties = d
        return goal_model_financials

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
