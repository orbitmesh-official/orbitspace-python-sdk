from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemoryProvenance")


@_attrs_define
class MemoryProvenance:
    """
    Attributes:
        source_kind (str | Unset):
        source_id (str | Unset):
        source_uri (str | Unset):
        captured_at (datetime.datetime | Unset):
    """

    source_kind: str | Unset = UNSET
    source_id: str | Unset = UNSET
    source_uri: str | Unset = UNSET
    captured_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_kind = self.source_kind

        source_id = self.source_id

        source_uri = self.source_uri

        captured_at: str | Unset = UNSET
        if not isinstance(self.captured_at, Unset):
            captured_at = self.captured_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if source_uri is not UNSET:
            field_dict["source_uri"] = source_uri
        if captured_at is not UNSET:
            field_dict["captured_at"] = captured_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_kind = d.pop("source_kind", UNSET)

        source_id = d.pop("source_id", UNSET)

        source_uri = d.pop("source_uri", UNSET)

        _captured_at = d.pop("captured_at", UNSET)
        captured_at: datetime.datetime | Unset
        if isinstance(_captured_at, Unset):
            captured_at = UNSET
        else:
            captured_at = isoparse(_captured_at)

        memory_provenance = cls(
            source_kind=source_kind,
            source_id=source_id,
            source_uri=source_uri,
            captured_at=captured_at,
        )

        memory_provenance.additional_properties = d
        return memory_provenance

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
