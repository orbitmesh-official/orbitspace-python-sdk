from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.automation_schedule_time import AutomationScheduleTime


T = TypeVar("T", bound="PreviewAutomationScheduleResponse")


@_attrs_define
class PreviewAutomationScheduleResponse:
    """
    Attributes:
        times (list[AutomationScheduleTime] | Unset):
        missing_time (str | Unset):
        repeated_time (str | Unset):
    """

    times: list[AutomationScheduleTime] | Unset = UNSET
    missing_time: str | Unset = UNSET
    repeated_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        times: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.times, Unset):
            times = []
            for times_item_data in self.times:
                times_item = times_item_data.to_dict()
                times.append(times_item)

        missing_time = self.missing_time

        repeated_time = self.repeated_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if times is not UNSET:
            field_dict["times"] = times
        if missing_time is not UNSET:
            field_dict["missing_time"] = missing_time
        if repeated_time is not UNSET:
            field_dict["repeated_time"] = repeated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automation_schedule_time import AutomationScheduleTime

        d = dict(src_dict)
        _times = d.pop("times", UNSET)
        times: list[AutomationScheduleTime] | Unset = UNSET
        if _times is not UNSET:
            times = []
            for times_item_data in _times:
                times_item = AutomationScheduleTime.from_dict(times_item_data)

                times.append(times_item)

        missing_time = d.pop("missing_time", UNSET)

        repeated_time = d.pop("repeated_time", UNSET)

        preview_automation_schedule_response = cls(
            times=times,
            missing_time=missing_time,
            repeated_time=repeated_time,
        )

        preview_automation_schedule_response.additional_properties = d
        return preview_automation_schedule_response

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
