from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workspace_chunk import WorkspaceChunk


T = TypeVar("T", bound="WorkspaceSnapshotEntry")


@_attrs_define
class WorkspaceSnapshotEntry:
    """
    Attributes:
        path (str | Unset):
        type_ (str | Unset):
        mode (int | Unset):
        size_bytes (str | Unset):
        chunks (list[WorkspaceChunk] | Unset):
        link_target (str | Unset):
    """

    path: str | Unset = UNSET
    type_: str | Unset = UNSET
    mode: int | Unset = UNSET
    size_bytes: str | Unset = UNSET
    chunks: list[WorkspaceChunk] | Unset = UNSET
    link_target: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        type_ = self.type_

        mode = self.mode

        size_bytes = self.size_bytes

        chunks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.chunks, Unset):
            chunks = []
            for chunks_item_data in self.chunks:
                chunks_item = chunks_item_data.to_dict()
                chunks.append(chunks_item)

        link_target = self.link_target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if type_ is not UNSET:
            field_dict["type"] = type_
        if mode is not UNSET:
            field_dict["mode"] = mode
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if chunks is not UNSET:
            field_dict["chunks"] = chunks
        if link_target is not UNSET:
            field_dict["link_target"] = link_target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workspace_chunk import WorkspaceChunk

        d = dict(src_dict)
        path = d.pop("path", UNSET)

        type_ = d.pop("type", UNSET)

        mode = d.pop("mode", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        _chunks = d.pop("chunks", UNSET)
        chunks: list[WorkspaceChunk] | Unset = UNSET
        if _chunks is not UNSET:
            chunks = []
            for chunks_item_data in _chunks:
                chunks_item = WorkspaceChunk.from_dict(chunks_item_data)

                chunks.append(chunks_item)

        link_target = d.pop("link_target", UNSET)

        workspace_snapshot_entry = cls(
            path=path,
            type_=type_,
            mode=mode,
            size_bytes=size_bytes,
            chunks=chunks,
            link_target=link_target,
        )

        workspace_snapshot_entry.additional_properties = d
        return workspace_snapshot_entry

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
