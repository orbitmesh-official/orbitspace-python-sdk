from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelAllocationSpending")


@_attrs_define
class ModelAllocationSpending:
    """
    Attributes:
        tenant_id (str | Unset):
        model_allocation_id (str | Unset):
        configuration_version_id (str | Unset):
        currency (str | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        limit_microunits (str | Unset):
        posted_microunits (str | Unset): Exact decimal integers; unsettled exposure is distinct from posted charges.
        reserved_microunits (str | Unset):
        available_microunits (str | Unset):
        unknown_runs (str | Unset):
        uncertain_requests (str | Unset):
        status (str | Unset):
        next_change_at (datetime.datetime | Unset): Earliest prepared-request expiry or UTC month rollover. Clients can
             schedule one refresh at this deadline instead of polling balances.
    """

    tenant_id: str | Unset = UNSET
    model_allocation_id: str | Unset = UNSET
    configuration_version_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    limit_microunits: str | Unset = UNSET
    posted_microunits: str | Unset = UNSET
    reserved_microunits: str | Unset = UNSET
    available_microunits: str | Unset = UNSET
    unknown_runs: str | Unset = UNSET
    uncertain_requests: str | Unset = UNSET
    status: str | Unset = UNSET
    next_change_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        model_allocation_id = self.model_allocation_id

        configuration_version_id = self.configuration_version_id

        currency = self.currency

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        limit_microunits = self.limit_microunits

        posted_microunits = self.posted_microunits

        reserved_microunits = self.reserved_microunits

        available_microunits = self.available_microunits

        unknown_runs = self.unknown_runs

        uncertain_requests = self.uncertain_requests

        status = self.status

        next_change_at: str | Unset = UNSET
        if not isinstance(self.next_change_at, Unset):
            next_change_at = self.next_change_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if model_allocation_id is not UNSET:
            field_dict["model_allocation_id"] = model_allocation_id
        if configuration_version_id is not UNSET:
            field_dict["configuration_version_id"] = configuration_version_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if limit_microunits is not UNSET:
            field_dict["limit_microunits"] = limit_microunits
        if posted_microunits is not UNSET:
            field_dict["posted_microunits"] = posted_microunits
        if reserved_microunits is not UNSET:
            field_dict["reserved_microunits"] = reserved_microunits
        if available_microunits is not UNSET:
            field_dict["available_microunits"] = available_microunits
        if unknown_runs is not UNSET:
            field_dict["unknown_runs"] = unknown_runs
        if uncertain_requests is not UNSET:
            field_dict["uncertain_requests"] = uncertain_requests
        if status is not UNSET:
            field_dict["status"] = status
        if next_change_at is not UNSET:
            field_dict["next_change_at"] = next_change_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tenant_id = d.pop("tenant_id", UNSET)

        model_allocation_id = d.pop("model_allocation_id", UNSET)

        configuration_version_id = d.pop("configuration_version_id", UNSET)

        currency = d.pop("currency", UNSET)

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

        limit_microunits = d.pop("limit_microunits", UNSET)

        posted_microunits = d.pop("posted_microunits", UNSET)

        reserved_microunits = d.pop("reserved_microunits", UNSET)

        available_microunits = d.pop("available_microunits", UNSET)

        unknown_runs = d.pop("unknown_runs", UNSET)

        uncertain_requests = d.pop("uncertain_requests", UNSET)

        status = d.pop("status", UNSET)

        _next_change_at = d.pop("next_change_at", UNSET)
        next_change_at: datetime.datetime | Unset
        if isinstance(_next_change_at, Unset):
            next_change_at = UNSET
        else:
            next_change_at = isoparse(_next_change_at)

        model_allocation_spending = cls(
            tenant_id=tenant_id,
            model_allocation_id=model_allocation_id,
            configuration_version_id=configuration_version_id,
            currency=currency,
            period_start=period_start,
            period_end=period_end,
            limit_microunits=limit_microunits,
            posted_microunits=posted_microunits,
            reserved_microunits=reserved_microunits,
            available_microunits=available_microunits,
            unknown_runs=unknown_runs,
            uncertain_requests=uncertain_requests,
            status=status,
            next_change_at=next_change_at,
        )

        model_allocation_spending.additional_properties = d
        return model_allocation_spending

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
