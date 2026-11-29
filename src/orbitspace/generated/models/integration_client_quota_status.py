from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_quota_policy import ApplicationQuotaPolicy
    from ..models.model_charge_spending import ModelChargeSpending
    from ..models.usage_quota_amounts import UsageQuotaAmounts


T = TypeVar("T", bound="IntegrationClientQuotaStatus")


@_attrs_define
class IntegrationClientQuotaStatus:
    """
    Attributes:
        model_spending (ModelChargeSpending | Unset): Exact money and unsettled exposure shared by tenant/application
            quotas.
             A nil legacy quota limit means unlimited; an unknown available amount never
             becomes a zero balance. Monetary sums do not have an int64 aggregate ceiling.
        integration_client_id (str | Unset):
        policy (ApplicationQuotaPolicy | Unset): UTC calendar-month limits. Zero inherits the tenant limit without
            adding
             an application limit. Every Agent Run, including delegates and retries,
             belongs to the initiating application. Cache tokens remain input tokens.
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        admitted_runs (str | Unset):
        active_runs (str | Unset):
        used (UsageQuotaAmounts | Unset):
        reserved (UsageQuotaAmounts | Unset):
        exhausted_dimensions (list[str] | Unset):
    """

    model_spending: ModelChargeSpending | Unset = UNSET
    integration_client_id: str | Unset = UNSET
    policy: ApplicationQuotaPolicy | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    admitted_runs: str | Unset = UNSET
    active_runs: str | Unset = UNSET
    used: UsageQuotaAmounts | Unset = UNSET
    reserved: UsageQuotaAmounts | Unset = UNSET
    exhausted_dimensions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model_spending: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_spending, Unset):
            model_spending = self.model_spending.to_dict()

        integration_client_id = self.integration_client_id

        policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = self.policy.to_dict()

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        admitted_runs = self.admitted_runs

        active_runs = self.active_runs

        used: dict[str, Any] | Unset = UNSET
        if not isinstance(self.used, Unset):
            used = self.used.to_dict()

        reserved: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reserved, Unset):
            reserved = self.reserved.to_dict()

        exhausted_dimensions: list[str] | Unset = UNSET
        if not isinstance(self.exhausted_dimensions, Unset):
            exhausted_dimensions = self.exhausted_dimensions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model_spending is not UNSET:
            field_dict["model_spending"] = model_spending
        if integration_client_id is not UNSET:
            field_dict["integration_client_id"] = integration_client_id
        if policy is not UNSET:
            field_dict["policy"] = policy
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if admitted_runs is not UNSET:
            field_dict["admitted_runs"] = admitted_runs
        if active_runs is not UNSET:
            field_dict["active_runs"] = active_runs
        if used is not UNSET:
            field_dict["used"] = used
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if exhausted_dimensions is not UNSET:
            field_dict["exhausted_dimensions"] = exhausted_dimensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_quota_policy import ApplicationQuotaPolicy
        from ..models.model_charge_spending import ModelChargeSpending
        from ..models.usage_quota_amounts import UsageQuotaAmounts

        d = dict(src_dict)
        _model_spending = d.pop("model_spending", UNSET)
        model_spending: ModelChargeSpending | Unset
        if isinstance(_model_spending, Unset):
            model_spending = UNSET
        else:
            model_spending = ModelChargeSpending.from_dict(_model_spending)

        integration_client_id = d.pop("integration_client_id", UNSET)

        _policy = d.pop("policy", UNSET)
        policy: ApplicationQuotaPolicy | Unset
        if isinstance(_policy, Unset):
            policy = UNSET
        else:
            policy = ApplicationQuotaPolicy.from_dict(_policy)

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

        admitted_runs = d.pop("admitted_runs", UNSET)

        active_runs = d.pop("active_runs", UNSET)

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

        exhausted_dimensions = cast(list[str], d.pop("exhausted_dimensions", UNSET))

        integration_client_quota_status = cls(
            model_spending=model_spending,
            integration_client_id=integration_client_id,
            policy=policy,
            period_start=period_start,
            period_end=period_end,
            admitted_runs=admitted_runs,
            active_runs=active_runs,
            used=used,
            reserved=reserved,
            exhausted_dimensions=exhausted_dimensions,
        )

        integration_client_quota_status.additional_properties = d
        return integration_client_quota_status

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
