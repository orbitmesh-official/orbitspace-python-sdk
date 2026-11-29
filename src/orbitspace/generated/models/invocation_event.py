from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invocation_event_data import InvocationEventData


T = TypeVar("T", bound="InvocationEvent")


@_attrs_define
class InvocationEvent:
    """InvocationEvent is the stable, application-facing projection of an
    execution event. It deliberately omits internal Task/Run identifiers and
    raw provider or tool payloads.

       Attributes:
           event_id (str | Unset):
           schema_version (int | Unset):
           type_ (str | Unset):
           invocation_id (str | Unset):
           sequence (str | Unset):
           occurred_at (datetime.datetime | Unset):
           change_type (str | Unset):
           data (InvocationEventData | Unset):
    """

    event_id: str | Unset = UNSET
    schema_version: int | Unset = UNSET
    type_: str | Unset = UNSET
    invocation_id: str | Unset = UNSET
    sequence: str | Unset = UNSET
    occurred_at: datetime.datetime | Unset = UNSET
    change_type: str | Unset = UNSET
    data: InvocationEventData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_id = self.event_id

        schema_version = self.schema_version

        type_ = self.type_

        invocation_id = self.invocation_id

        sequence = self.sequence

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        change_type = self.change_type

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if type_ is not UNSET:
            field_dict["type"] = type_
        if invocation_id is not UNSET:
            field_dict["invocation_id"] = invocation_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if change_type is not UNSET:
            field_dict["change_type"] = change_type
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invocation_event_data import InvocationEventData

        d = dict(src_dict)
        event_id = d.pop("event_id", UNSET)

        schema_version = d.pop("schema_version", UNSET)

        type_ = d.pop("type", UNSET)

        invocation_id = d.pop("invocation_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = isoparse(_occurred_at)

        change_type = d.pop("change_type", UNSET)

        _data = d.pop("data", UNSET)
        data: InvocationEventData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = InvocationEventData.from_dict(_data)

        invocation_event = cls(
            event_id=event_id,
            schema_version=schema_version,
            type_=type_,
            invocation_id=invocation_id,
            sequence=sequence,
            occurred_at=occurred_at,
            change_type=change_type,
            data=data,
        )

        invocation_event.additional_properties = d
        return invocation_event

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
