from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commercial_consumption_record import CommercialConsumptionRecord


T = TypeVar("T", bound="CommercialExecutionRecord")


@_attrs_define
class CommercialExecutionRecord:
    """
    Attributes:
        id (str | Unset):
        root_kind (str | Unset):
        root_id (str | Unset):
        status (str | Unset):
        consumed_units (str | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        first_started_at (datetime.datetime | Unset):
        entries (list[CommercialConsumptionRecord] | Unset):
    """

    id: str | Unset = UNSET
    root_kind: str | Unset = UNSET
    root_id: str | Unset = UNSET
    status: str | Unset = UNSET
    consumed_units: str | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    first_started_at: datetime.datetime | Unset = UNSET
    entries: list[CommercialConsumptionRecord] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        root_kind = self.root_kind

        root_id = self.root_id

        status = self.status

        consumed_units = self.consumed_units

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        first_started_at: str | Unset = UNSET
        if not isinstance(self.first_started_at, Unset):
            first_started_at = self.first_started_at.isoformat()

        entries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item = entries_item_data.to_dict()
                entries.append(entries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if root_kind is not UNSET:
            field_dict["root_kind"] = root_kind
        if root_id is not UNSET:
            field_dict["root_id"] = root_id
        if status is not UNSET:
            field_dict["status"] = status
        if consumed_units is not UNSET:
            field_dict["consumed_units"] = consumed_units
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if first_started_at is not UNSET:
            field_dict["first_started_at"] = first_started_at
        if entries is not UNSET:
            field_dict["entries"] = entries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commercial_consumption_record import CommercialConsumptionRecord

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        root_kind = d.pop("root_kind", UNSET)

        root_id = d.pop("root_id", UNSET)

        status = d.pop("status", UNSET)

        consumed_units = d.pop("consumed_units", UNSET)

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

        _first_started_at = d.pop("first_started_at", UNSET)
        first_started_at: datetime.datetime | Unset
        if isinstance(_first_started_at, Unset):
            first_started_at = UNSET
        else:
            first_started_at = isoparse(_first_started_at)

        _entries = d.pop("entries", UNSET)
        entries: list[CommercialConsumptionRecord] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:
                entries_item = CommercialConsumptionRecord.from_dict(entries_item_data)

                entries.append(entries_item)

        commercial_execution_record = cls(
            id=id,
            root_kind=root_kind,
            root_id=root_id,
            status=status,
            consumed_units=consumed_units,
            period_start=period_start,
            period_end=period_end,
            first_started_at=first_started_at,
            entries=entries,
        )

        commercial_execution_record.additional_properties = d
        return commercial_execution_record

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
