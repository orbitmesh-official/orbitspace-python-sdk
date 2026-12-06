from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeFinancialEntry")


@_attrs_define
class RuntimeFinancialEntry:
    """
    Attributes:
        id (str | Unset):
        run_id (str | Unset):
        task_id (str | Unset):
        segment_id (str | Unset):
        currency (str | Unset):
        status (str | Unset):
        amount_microunits (str | Unset):
        duration_ms (str | Unset):
        quote_digest (str | Unset):
        observed_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    segment_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    status: str | Unset = UNSET
    amount_microunits: str | Unset = UNSET
    duration_ms: str | Unset = UNSET
    quote_digest: str | Unset = UNSET
    observed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        run_id = self.run_id

        task_id = self.task_id

        segment_id = self.segment_id

        currency = self.currency

        status = self.status

        amount_microunits = self.amount_microunits

        duration_ms = self.duration_ms

        quote_digest = self.quote_digest

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if segment_id is not UNSET:
            field_dict["segment_id"] = segment_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if amount_microunits is not UNSET:
            field_dict["amount_microunits"] = amount_microunits
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if quote_digest is not UNSET:
            field_dict["quote_digest"] = quote_digest
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        run_id = d.pop("run_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        segment_id = d.pop("segment_id", UNSET)

        currency = d.pop("currency", UNSET)

        status = d.pop("status", UNSET)

        amount_microunits = d.pop("amount_microunits", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        quote_digest = d.pop("quote_digest", UNSET)

        _observed_at = d.pop("observed_at", UNSET)
        observed_at: datetime.datetime | Unset
        if isinstance(_observed_at, Unset):
            observed_at = UNSET
        else:
            observed_at = isoparse(_observed_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        runtime_financial_entry = cls(
            id=id,
            run_id=run_id,
            task_id=task_id,
            segment_id=segment_id,
            currency=currency,
            status=status,
            amount_microunits=amount_microunits,
            duration_ms=duration_ms,
            quote_digest=quote_digest,
            observed_at=observed_at,
            created_at=created_at,
        )

        runtime_financial_entry.additional_properties = d
        return runtime_financial_entry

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
