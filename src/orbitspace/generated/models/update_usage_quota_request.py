from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_quota_amounts import UsageQuotaAmounts


T = TypeVar("T", bound="UpdateUsageQuotaRequest")


@_attrs_define
class UpdateUsageQuotaRequest:
    """
    Attributes:
        expected_version (str | Unset):
        currency (str | Unset):
        limits (UsageQuotaAmounts | Unset):
        alert_threshold_percent (int | Unset):
        idempotency_key (str | Unset):
    """

    expected_version: str | Unset = UNSET
    currency: str | Unset = UNSET
    limits: UsageQuotaAmounts | Unset = UNSET
    alert_threshold_percent: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expected_version = self.expected_version

        currency = self.currency

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        alert_threshold_percent = self.alert_threshold_percent

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expected_version is not UNSET:
            field_dict["expected_version"] = expected_version
        if currency is not UNSET:
            field_dict["currency"] = currency
        if limits is not UNSET:
            field_dict["limits"] = limits
        if alert_threshold_percent is not UNSET:
            field_dict["alert_threshold_percent"] = alert_threshold_percent
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_quota_amounts import UsageQuotaAmounts

        d = dict(src_dict)
        expected_version = d.pop("expected_version", UNSET)

        currency = d.pop("currency", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: UsageQuotaAmounts | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = UsageQuotaAmounts.from_dict(_limits)

        alert_threshold_percent = d.pop("alert_threshold_percent", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        update_usage_quota_request = cls(
            expected_version=expected_version,
            currency=currency,
            limits=limits,
            alert_threshold_percent=alert_threshold_percent,
            idempotency_key=idempotency_key,
        )

        update_usage_quota_request.additional_properties = d
        return update_usage_quota_request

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
