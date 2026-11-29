from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcp_discovery import MCPDiscovery


T = TypeVar("T", bound="ListMCPDiscoveriesResponse")


@_attrs_define
class ListMCPDiscoveriesResponse:
    """
    Attributes:
        discoveries (list[MCPDiscovery] | Unset):
        next_page_token (str | Unset):
        latest_successful (MCPDiscovery | Unset):
    """

    discoveries: list[MCPDiscovery] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    latest_successful: MCPDiscovery | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        discoveries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.discoveries, Unset):
            discoveries = []
            for discoveries_item_data in self.discoveries:
                discoveries_item = discoveries_item_data.to_dict()
                discoveries.append(discoveries_item)

        next_page_token = self.next_page_token

        latest_successful: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_successful, Unset):
            latest_successful = self.latest_successful.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if discoveries is not UNSET:
            field_dict["discoveries"] = discoveries
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token
        if latest_successful is not UNSET:
            field_dict["latest_successful"] = latest_successful

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcp_discovery import MCPDiscovery

        d = dict(src_dict)
        _discoveries = d.pop("discoveries", UNSET)
        discoveries: list[MCPDiscovery] | Unset = UNSET
        if _discoveries is not UNSET:
            discoveries = []
            for discoveries_item_data in _discoveries:
                discoveries_item = MCPDiscovery.from_dict(discoveries_item_data)

                discoveries.append(discoveries_item)

        next_page_token = d.pop("next_page_token", UNSET)

        _latest_successful = d.pop("latest_successful", UNSET)
        latest_successful: MCPDiscovery | Unset
        if isinstance(_latest_successful, Unset):
            latest_successful = UNSET
        else:
            latest_successful = MCPDiscovery.from_dict(_latest_successful)

        list_mcp_discoveries_response = cls(
            discoveries=discoveries,
            next_page_token=next_page_token,
            latest_successful=latest_successful,
        )

        list_mcp_discoveries_response.additional_properties = d
        return list_mcp_discoveries_response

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
