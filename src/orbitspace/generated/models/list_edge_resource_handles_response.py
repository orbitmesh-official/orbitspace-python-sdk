from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.edge_resource_handle import EdgeResourceHandle


T = TypeVar("T", bound="ListEdgeResourceHandlesResponse")


@_attrs_define
class ListEdgeResourceHandlesResponse:
    """
    Attributes:
        handles (list[EdgeResourceHandle] | Unset):
    """

    handles: list[EdgeResourceHandle] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        handles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.handles, Unset):
            handles = []
            for handles_item_data in self.handles:
                handles_item = handles_item_data.to_dict()
                handles.append(handles_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if handles is not UNSET:
            field_dict["handles"] = handles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.edge_resource_handle import EdgeResourceHandle

        d = dict(src_dict)
        _handles = d.pop("handles", UNSET)
        handles: list[EdgeResourceHandle] | Unset = UNSET
        if _handles is not UNSET:
            handles = []
            for handles_item_data in _handles:
                handles_item = EdgeResourceHandle.from_dict(handles_item_data)

                handles.append(handles_item)

        list_edge_resource_handles_response = cls(
            handles=handles,
        )

        list_edge_resource_handles_response.additional_properties = d
        return list_edge_resource_handles_response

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
