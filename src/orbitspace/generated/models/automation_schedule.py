from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationSchedule")


@_attrs_define
class AutomationSchedule:
    """
    Attributes:
        source_id (str | Unset):
        version_id (str | Unset):
        version (int | Unset):
        state_version (str | Unset):
        definition_json (str | Unset):
        next_fire_at (datetime.datetime | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
    """

    source_id: str | Unset = UNSET
    version_id: str | Unset = UNSET
    version: int | Unset = UNSET
    state_version: str | Unset = UNSET
    definition_json: str | Unset = UNSET
    next_fire_at: datetime.datetime | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        version_id = self.version_id

        version = self.version

        state_version = self.state_version

        definition_json = self.definition_json

        next_fire_at: str | Unset = UNSET
        if not isinstance(self.next_fire_at, Unset):
            next_fire_at = self.next_fire_at.isoformat()

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if version is not UNSET:
            field_dict["version"] = version
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if definition_json is not UNSET:
            field_dict["definition_json"] = definition_json
        if next_fire_at is not UNSET:
            field_dict["next_fire_at"] = next_fire_at
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        version_id = d.pop("version_id", UNSET)

        version = d.pop("version", UNSET)

        state_version = d.pop("state_version", UNSET)

        definition_json = d.pop("definition_json", UNSET)

        _next_fire_at = d.pop("next_fire_at", UNSET)
        next_fire_at: datetime.datetime | Unset
        if isinstance(_next_fire_at, Unset):
            next_fire_at = UNSET
        else:
            next_fire_at = isoparse(_next_fire_at)

        created_by = d.pop("created_by", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        automation_schedule = cls(
            source_id=source_id,
            version_id=version_id,
            version=version,
            state_version=state_version,
            definition_json=definition_json,
            next_fire_at=next_fire_at,
            created_by=created_by,
            created_at=created_at,
        )

        automation_schedule.additional_properties = d
        return automation_schedule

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
