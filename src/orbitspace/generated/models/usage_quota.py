from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_quota_amounts import UsageQuotaAmounts


T = TypeVar("T", bound="UsageQuota")


@_attrs_define
class UsageQuota:
    """
    Attributes:
        tenant_id (str | Unset):
        version (str | Unset):
        currency (str | Unset):
        limits (UsageQuotaAmounts | Unset):
        alert_threshold_percent (int | Unset):
        created_by (str | Unset):
        updated_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    tenant_id: str | Unset = UNSET
    version: str | Unset = UNSET
    currency: str | Unset = UNSET
    limits: UsageQuotaAmounts | Unset = UNSET
    alert_threshold_percent: int | Unset = UNSET
    created_by: str | Unset = UNSET
    updated_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        version = self.version

        currency = self.currency

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        alert_threshold_percent = self.alert_threshold_percent

        created_by = self.created_by

        updated_by = self.updated_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if version is not UNSET:
            field_dict["version"] = version
        if currency is not UNSET:
            field_dict["currency"] = currency
        if limits is not UNSET:
            field_dict["limits"] = limits
        if alert_threshold_percent is not UNSET:
            field_dict["alert_threshold_percent"] = alert_threshold_percent
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if updated_by is not UNSET:
            field_dict["updated_by"] = updated_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_quota_amounts import UsageQuotaAmounts

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id", UNSET)

        version = d.pop("version", UNSET)

        currency = d.pop("currency", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: UsageQuotaAmounts | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = UsageQuotaAmounts.from_dict(_limits)

        alert_threshold_percent = d.pop("alert_threshold_percent", UNSET)

        created_by = d.pop("created_by", UNSET)

        updated_by = d.pop("updated_by", UNSET)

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

        usage_quota = cls(
            tenant_id=tenant_id,
            version=version,
            currency=currency,
            limits=limits,
            alert_threshold_percent=alert_threshold_percent,
            created_by=created_by,
            updated_by=updated_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        usage_quota.additional_properties = d
        return usage_quota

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
