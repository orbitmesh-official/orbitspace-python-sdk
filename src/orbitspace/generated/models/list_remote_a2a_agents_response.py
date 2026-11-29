from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remote_a2a_agent import RemoteA2AAgent


T = TypeVar("T", bound="ListRemoteA2AAgentsResponse")


@_attrs_define
class ListRemoteA2AAgentsResponse:
    """
    Attributes:
        agents (list[RemoteA2AAgent] | Unset):
        next_page_token (str | Unset):
    """

    agents: list[RemoteA2AAgent] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.agents, Unset):
            agents = []
            for agents_item_data in self.agents:
                agents_item = agents_item_data.to_dict()
                agents.append(agents_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agents is not UNSET:
            field_dict["agents"] = agents
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.remote_a2a_agent import RemoteA2AAgent

        d = dict(src_dict)
        _agents = d.pop("agents", UNSET)
        agents: list[RemoteA2AAgent] | Unset = UNSET
        if _agents is not UNSET:
            agents = []
            for agents_item_data in _agents:
                agents_item = RemoteA2AAgent.from_dict(agents_item_data)

                agents.append(agents_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_remote_a2a_agents_response = cls(
            agents=agents,
            next_page_token=next_page_token,
        )

        list_remote_a2a_agents_response.additional_properties = d
        return list_remote_a2a_agents_response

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
