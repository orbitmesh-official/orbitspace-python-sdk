from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemoryContentPage")


@_attrs_define
class MemoryContentPage:
    """
    Attributes:
        id (str | Unset):
        content_digest (str | Unset):
        content (str | Unset):
        offset_bytes (str | Unset):
        next_offset_bytes (str | Unset):
        total_bytes (str | Unset):
        eof (bool | Unset):
    """

    id: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    content: str | Unset = UNSET
    offset_bytes: str | Unset = UNSET
    next_offset_bytes: str | Unset = UNSET
    total_bytes: str | Unset = UNSET
    eof: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        content_digest = self.content_digest

        content = self.content

        offset_bytes = self.offset_bytes

        next_offset_bytes = self.next_offset_bytes

        total_bytes = self.total_bytes

        eof = self.eof

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if content is not UNSET:
            field_dict["content"] = content
        if offset_bytes is not UNSET:
            field_dict["offset_bytes"] = offset_bytes
        if next_offset_bytes is not UNSET:
            field_dict["next_offset_bytes"] = next_offset_bytes
        if total_bytes is not UNSET:
            field_dict["total_bytes"] = total_bytes
        if eof is not UNSET:
            field_dict["eof"] = eof

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        content = d.pop("content", UNSET)

        offset_bytes = d.pop("offset_bytes", UNSET)

        next_offset_bytes = d.pop("next_offset_bytes", UNSET)

        total_bytes = d.pop("total_bytes", UNSET)

        eof = d.pop("eof", UNSET)

        memory_content_page = cls(
            id=id,
            content_digest=content_digest,
            content=content,
            offset_bytes=offset_bytes,
            next_offset_bytes=next_offset_bytes,
            total_bytes=total_bytes,
            eof=eof,
        )

        memory_content_page.additional_properties = d
        return memory_content_page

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
