from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_charge_spending import ModelChargeSpending
    from ..models.usage_quota import UsageQuota
    from ..models.usage_quota_amounts import UsageQuotaAmounts


T = TypeVar("T", bound="UsageQuotaStatus")


@_attrs_define
class UsageQuotaStatus:
    """
    Attributes:
        model_spending (ModelChargeSpending | Unset): Exact money and unsettled exposure shared by tenant/application
            quotas.
             A nil legacy quota limit means unlimited; an unknown available amount never
             becomes a zero balance. Monetary sums do not have an int64 aggregate ceiling.
        quota (UsageQuota | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        used (UsageQuotaAmounts | Unset):
        reserved (UsageQuotaAmounts | Unset):
        remaining (UsageQuotaAmounts | Unset):
        exhausted_dimensions (list[str] | Unset):
        unlimited_dimensions (list[str] | Unset):
        alerting_dimensions (list[str] | Unset):
    """

    model_spending: ModelChargeSpending | Unset = UNSET
    quota: UsageQuota | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    used: UsageQuotaAmounts | Unset = UNSET
    reserved: UsageQuotaAmounts | Unset = UNSET
    remaining: UsageQuotaAmounts | Unset = UNSET
    exhausted_dimensions: list[str] | Unset = UNSET
    unlimited_dimensions: list[str] | Unset = UNSET
    alerting_dimensions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model_spending: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_spending, Unset):
            model_spending = self.model_spending.to_dict()

        quota: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quota, Unset):
            quota = self.quota.to_dict()

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        used: dict[str, Any] | Unset = UNSET
        if not isinstance(self.used, Unset):
            used = self.used.to_dict()

        reserved: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reserved, Unset):
            reserved = self.reserved.to_dict()

        remaining: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remaining, Unset):
            remaining = self.remaining.to_dict()

        exhausted_dimensions: list[str] | Unset = UNSET
        if not isinstance(self.exhausted_dimensions, Unset):
            exhausted_dimensions = self.exhausted_dimensions

        unlimited_dimensions: list[str] | Unset = UNSET
        if not isinstance(self.unlimited_dimensions, Unset):
            unlimited_dimensions = self.unlimited_dimensions

        alerting_dimensions: list[str] | Unset = UNSET
        if not isinstance(self.alerting_dimensions, Unset):
            alerting_dimensions = self.alerting_dimensions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model_spending is not UNSET:
            field_dict["model_spending"] = model_spending
        if quota is not UNSET:
            field_dict["quota"] = quota
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if used is not UNSET:
            field_dict["used"] = used
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if exhausted_dimensions is not UNSET:
            field_dict["exhausted_dimensions"] = exhausted_dimensions
        if unlimited_dimensions is not UNSET:
            field_dict["unlimited_dimensions"] = unlimited_dimensions
        if alerting_dimensions is not UNSET:
            field_dict["alerting_dimensions"] = alerting_dimensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_charge_spending import ModelChargeSpending
        from ..models.usage_quota import UsageQuota
        from ..models.usage_quota_amounts import UsageQuotaAmounts

        d = dict(src_dict)
        _model_spending = d.pop("model_spending", UNSET)
        model_spending: ModelChargeSpending | Unset
        if isinstance(_model_spending, Unset):
            model_spending = UNSET
        else:
            model_spending = ModelChargeSpending.from_dict(_model_spending)

        _quota = d.pop("quota", UNSET)
        quota: UsageQuota | Unset
        if isinstance(_quota, Unset):
            quota = UNSET
        else:
            quota = UsageQuota.from_dict(_quota)

        _period_start = d.pop("period_start", UNSET)
        period_start: datetime.datetime | Unset
        if isinstance(_period_start, Unset):
            period_start = UNSET
        else:
            period_start = isoparse(_period_start)

        _period_end = d.pop("period_end", UNSET)
        period_end: datetime.datetime | Unset
        if isinstance(_period_end, Unset):
            period_end = UNSET
        else:
            period_end = isoparse(_period_end)

        _used = d.pop("used", UNSET)
        used: UsageQuotaAmounts | Unset
        if isinstance(_used, Unset):
            used = UNSET
        else:
            used = UsageQuotaAmounts.from_dict(_used)

        _reserved = d.pop("reserved", UNSET)
        reserved: UsageQuotaAmounts | Unset
        if isinstance(_reserved, Unset):
            reserved = UNSET
        else:
            reserved = UsageQuotaAmounts.from_dict(_reserved)

        _remaining = d.pop("remaining", UNSET)
        remaining: UsageQuotaAmounts | Unset
        if isinstance(_remaining, Unset):
            remaining = UNSET
        else:
            remaining = UsageQuotaAmounts.from_dict(_remaining)

        exhausted_dimensions = cast(list[str], d.pop("exhausted_dimensions", UNSET))

        unlimited_dimensions = cast(list[str], d.pop("unlimited_dimensions", UNSET))

        alerting_dimensions = cast(list[str], d.pop("alerting_dimensions", UNSET))

        usage_quota_status = cls(
            model_spending=model_spending,
            quota=quota,
            period_start=period_start,
            period_end=period_end,
            used=used,
            reserved=reserved,
            remaining=remaining,
            exhausted_dimensions=exhausted_dimensions,
            unlimited_dimensions=unlimited_dimensions,
            alerting_dimensions=alerting_dimensions,
        )

        usage_quota_status.additional_properties = d
        return usage_quota_status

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
