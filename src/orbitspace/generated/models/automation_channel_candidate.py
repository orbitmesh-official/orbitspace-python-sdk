from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationChannelCandidate")


@_attrs_define
class AutomationChannelCandidate:
    """
    Attributes:
        actor_id (str | Unset):
        actor_label (str | Unset):
        chat_id (str | Unset):
        chat_label (str | Unset):
        private_chat (bool | Unset):
    """

    actor_id: str | Unset = UNSET
    actor_label: str | Unset = UNSET
    chat_id: str | Unset = UNSET
    chat_label: str | Unset = UNSET
    private_chat: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        actor_id = self.actor_id

        actor_label = self.actor_label

        chat_id = self.chat_id

        chat_label = self.chat_label

        private_chat = self.private_chat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if actor_id is not UNSET:
            field_dict["actor_id"] = actor_id
        if actor_label is not UNSET:
            field_dict["actor_label"] = actor_label
        if chat_id is not UNSET:
            field_dict["chat_id"] = chat_id
        if chat_label is not UNSET:
            field_dict["chat_label"] = chat_label
        if private_chat is not UNSET:
            field_dict["private_chat"] = private_chat

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        actor_id = d.pop("actor_id", UNSET)

        actor_label = d.pop("actor_label", UNSET)

        chat_id = d.pop("chat_id", UNSET)

        chat_label = d.pop("chat_label", UNSET)

        private_chat = d.pop("private_chat", UNSET)

        automation_channel_candidate = cls(
            actor_id=actor_id,
            actor_label=actor_label,
            chat_id=chat_id,
            chat_label=chat_label,
            private_chat=private_chat,
        )

        automation_channel_candidate.additional_properties = d
        return automation_channel_candidate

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
