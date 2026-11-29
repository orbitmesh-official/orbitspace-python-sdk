from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetChannelAccessRequest")


@_attrs_define
class SetChannelAccessRequest:
    """
    Attributes:
        source_id (str | Unset):
        id (str | Unset):
        expected_state_version (str | Unset):
        status (str | Unset): approved, denied or revoked; no role or execution authority is granted.
        actor_id (str | Unset): Omit id to grant/revoke an exact actor/chat pair, including legacy access.
        chat_id (str | Unset):
        private_chat (bool | Unset):
    """

    source_id: str | Unset = UNSET
    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    status: str | Unset = UNSET
    actor_id: str | Unset = UNSET
    chat_id: str | Unset = UNSET
    private_chat: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        id = self.id

        expected_state_version = self.expected_state_version

        status = self.status

        actor_id = self.actor_id

        chat_id = self.chat_id

        private_chat = self.private_chat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if status is not UNSET:
            field_dict["status"] = status
        if actor_id is not UNSET:
            field_dict["actor_id"] = actor_id
        if chat_id is not UNSET:
            field_dict["chat_id"] = chat_id
        if private_chat is not UNSET:
            field_dict["private_chat"] = private_chat

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        status = d.pop("status", UNSET)

        actor_id = d.pop("actor_id", UNSET)

        chat_id = d.pop("chat_id", UNSET)

        private_chat = d.pop("private_chat", UNSET)

        set_channel_access_request = cls(
            source_id=source_id,
            id=id,
            expected_state_version=expected_state_version,
            status=status,
            actor_id=actor_id,
            chat_id=chat_id,
            private_chat=private_chat,
        )

        set_channel_access_request.additional_properties = d
        return set_channel_access_request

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
