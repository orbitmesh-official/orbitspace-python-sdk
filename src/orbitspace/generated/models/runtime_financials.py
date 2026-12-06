from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_charge_segment import RuntimeChargeSegment
    from ..models.runtime_financial_total import RuntimeFinancialTotal


T = TypeVar("T", bound="RuntimeFinancials")


@_attrs_define
class RuntimeFinancials:
    """
    Attributes:
        tenant_id (str | Unset):
        run_id (str | Unset):
        task_id (str | Unset):
        goal_id (str | Unset):
        totals (list[RuntimeFinancialTotal] | Unset):
        segments (list[RuntimeChargeSegment] | Unset):
    """

    tenant_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    totals: list[RuntimeFinancialTotal] | Unset = UNSET
    segments: list[RuntimeChargeSegment] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        run_id = self.run_id

        task_id = self.task_id

        goal_id = self.goal_id

        totals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = []
            for totals_item_data in self.totals:
                totals_item = totals_item_data.to_dict()
                totals.append(totals_item)

        segments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.segments, Unset):
            segments = []
            for segments_item_data in self.segments:
                segments_item = segments_item_data.to_dict()
                segments.append(segments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if totals is not UNSET:
            field_dict["totals"] = totals
        if segments is not UNSET:
            field_dict["segments"] = segments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_charge_segment import RuntimeChargeSegment
        from ..models.runtime_financial_total import RuntimeFinancialTotal

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        _totals = d.pop("totals", UNSET)
        totals: list[RuntimeFinancialTotal] | Unset = UNSET
        if _totals is not UNSET:
            totals = []
            for totals_item_data in _totals:
                totals_item = RuntimeFinancialTotal.from_dict(totals_item_data)

                totals.append(totals_item)

        _segments = d.pop("segments", UNSET)
        segments: list[RuntimeChargeSegment] | Unset = UNSET
        if _segments is not UNSET:
            segments = []
            for segments_item_data in _segments:
                segments_item = RuntimeChargeSegment.from_dict(segments_item_data)

                segments.append(segments_item)

        runtime_financials = cls(
            tenant_id=tenant_id,
            run_id=run_id,
            task_id=task_id,
            goal_id=goal_id,
            totals=totals,
            segments=segments,
        )

        runtime_financials.additional_properties = d
        return runtime_financials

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
