from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_charge_spending import ModelChargeSpending


T = TypeVar("T", bound="UsageQuotaAlert")


@_attrs_define
class UsageQuotaAlert:
    """
    Attributes:
        model_spending (ModelChargeSpending | Unset): Exact money and unsettled exposure shared by tenant/application
            quotas.
             A nil legacy quota limit means unlimited; an unknown available amount never
             becomes a zero balance. Monetary sums do not have an int64 aggregate ceiling.
        id (str | Unset):
        tenant_id (str | Unset):
        usage_quota_id (str | Unset):
        quota_version (str | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        dimension (str | Unset):
        threshold_percent (int | Unset):
        threshold_value (str | Unset):
        limit_value (str | Unset):
        used_value (str | Unset):
        reserved_value (str | Unset):
        event_id (str | Unset):
        published_at (datetime.datetime | Unset):
        delivery_failed_at (datetime.datetime | Unset):
        last_error (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    model_spending: ModelChargeSpending | Unset = UNSET
    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    usage_quota_id: str | Unset = UNSET
    quota_version: str | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    dimension: str | Unset = UNSET
    threshold_percent: int | Unset = UNSET
    threshold_value: str | Unset = UNSET
    limit_value: str | Unset = UNSET
    used_value: str | Unset = UNSET
    reserved_value: str | Unset = UNSET
    event_id: str | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET
    delivery_failed_at: datetime.datetime | Unset = UNSET
    last_error: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model_spending: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_spending, Unset):
            model_spending = self.model_spending.to_dict()

        id = self.id

        tenant_id = self.tenant_id

        usage_quota_id = self.usage_quota_id

        quota_version = self.quota_version

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        dimension = self.dimension

        threshold_percent = self.threshold_percent

        threshold_value = self.threshold_value

        limit_value = self.limit_value

        used_value = self.used_value

        reserved_value = self.reserved_value

        event_id = self.event_id

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        delivery_failed_at: str | Unset = UNSET
        if not isinstance(self.delivery_failed_at, Unset):
            delivery_failed_at = self.delivery_failed_at.isoformat()

        last_error = self.last_error

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model_spending is not UNSET:
            field_dict["model_spending"] = model_spending
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if usage_quota_id is not UNSET:
            field_dict["usage_quota_id"] = usage_quota_id
        if quota_version is not UNSET:
            field_dict["quota_version"] = quota_version
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if dimension is not UNSET:
            field_dict["dimension"] = dimension
        if threshold_percent is not UNSET:
            field_dict["threshold_percent"] = threshold_percent
        if threshold_value is not UNSET:
            field_dict["threshold_value"] = threshold_value
        if limit_value is not UNSET:
            field_dict["limit_value"] = limit_value
        if used_value is not UNSET:
            field_dict["used_value"] = used_value
        if reserved_value is not UNSET:
            field_dict["reserved_value"] = reserved_value
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if delivery_failed_at is not UNSET:
            field_dict["delivery_failed_at"] = delivery_failed_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_charge_spending import ModelChargeSpending

        d = dict(src_dict)
        _model_spending = d.pop("model_spending", UNSET)
        model_spending: ModelChargeSpending | Unset
        if isinstance(_model_spending, Unset):
            model_spending = UNSET
        else:
            model_spending = ModelChargeSpending.from_dict(_model_spending)

        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        usage_quota_id = d.pop("usage_quota_id", UNSET)

        quota_version = d.pop("quota_version", UNSET)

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

        dimension = d.pop("dimension", UNSET)

        threshold_percent = d.pop("threshold_percent", UNSET)

        threshold_value = d.pop("threshold_value", UNSET)

        limit_value = d.pop("limit_value", UNSET)

        used_value = d.pop("used_value", UNSET)

        reserved_value = d.pop("reserved_value", UNSET)

        event_id = d.pop("event_id", UNSET)

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = isoparse(_published_at)

        _delivery_failed_at = d.pop("delivery_failed_at", UNSET)
        delivery_failed_at: datetime.datetime | Unset
        if isinstance(_delivery_failed_at, Unset):
            delivery_failed_at = UNSET
        else:
            delivery_failed_at = isoparse(_delivery_failed_at)

        last_error = d.pop("last_error", UNSET)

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

        usage_quota_alert = cls(
            model_spending=model_spending,
            id=id,
            tenant_id=tenant_id,
            usage_quota_id=usage_quota_id,
            quota_version=quota_version,
            period_start=period_start,
            period_end=period_end,
            dimension=dimension,
            threshold_percent=threshold_percent,
            threshold_value=threshold_value,
            limit_value=limit_value,
            used_value=used_value,
            reserved_value=reserved_value,
            event_id=event_id,
            published_at=published_at,
            delivery_failed_at=delivery_failed_at,
            last_error=last_error,
            created_at=created_at,
            updated_at=updated_at,
        )

        usage_quota_alert.additional_properties = d
        return usage_quota_alert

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
