from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationScheduleTime")


@_attrs_define
class AutomationScheduleTime:
    """
    Attributes:
        utc (datetime.datetime | Unset):
        local (str | Unset):
    """

    utc: datetime.datetime | Unset = UNSET
    local: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        utc: str | Unset = UNSET
        if not isinstance(self.utc, Unset):
            utc = self.utc.isoformat()

        local = self.local

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if utc is not UNSET:
            field_dict["utc"] = utc
        if local is not UNSET:
            field_dict["local"] = local

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _utc = d.pop("utc", UNSET)
        utc: datetime.datetime | Unset
        if isinstance(_utc, Unset):
            utc = UNSET
        else:
            utc = isoparse(_utc)

        local = d.pop("local", UNSET)

        automation_schedule_time = cls(
            utc=utc,
            local=local,
        )

        automation_schedule_time.additional_properties = d
        return automation_schedule_time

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
