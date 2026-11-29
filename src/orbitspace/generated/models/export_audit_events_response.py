from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExportAuditEventsResponse")


@_attrs_define
class ExportAuditEventsResponse:
    """
    Attributes:
        content_type (str | Unset):
        filename (str | Unset):
        sha256 (str | Unset):
        event_count (int | Unset):
        data (str | Unset):
    """

    content_type: str | Unset = UNSET
    filename: str | Unset = UNSET
    sha256: str | Unset = UNSET
    event_count: int | Unset = UNSET
    data: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content_type = self.content_type

        filename = self.filename

        sha256 = self.sha256

        event_count = self.event_count

        data = self.data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if filename is not UNSET:
            field_dict["filename"] = filename
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if event_count is not UNSET:
            field_dict["event_count"] = event_count
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_type = d.pop("content_type", UNSET)

        filename = d.pop("filename", UNSET)

        sha256 = d.pop("sha256", UNSET)

        event_count = d.pop("event_count", UNSET)

        data = d.pop("data", UNSET)

        export_audit_events_response = cls(
            content_type=content_type,
            filename=filename,
            sha256=sha256,
            event_count=event_count,
            data=data,
        )

        export_audit_events_response.additional_properties = d
        return export_audit_events_response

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
