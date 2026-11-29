from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChannelAccess")


@_attrs_define
class ChannelAccess:
    """Administrators manage access independently of immutable connection versions.
    Expired pending requests are shown as expired; approved grants have no code TTL.

       Attributes:
           id (str | Unset):
           actor_id (str | Unset):
           chat_id (str | Unset):
           actor_label (str | Unset):
           chat_label (str | Unset):
           private_chat (bool | Unset):
           status (str | Unset):
           pairing_code (str | Unset):
           expires_at (datetime.datetime | Unset):
           state_version (str | Unset):
           created_at (datetime.datetime | Unset):
           notification_status (str | Unset):
           notification_error (str | Unset):
           conversation_generation (str | Unset):
    """

    id: str | Unset = UNSET
    actor_id: str | Unset = UNSET
    chat_id: str | Unset = UNSET
    actor_label: str | Unset = UNSET
    chat_label: str | Unset = UNSET
    private_chat: bool | Unset = UNSET
    status: str | Unset = UNSET
    pairing_code: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    state_version: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    notification_status: str | Unset = UNSET
    notification_error: str | Unset = UNSET
    conversation_generation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        actor_id = self.actor_id

        chat_id = self.chat_id

        actor_label = self.actor_label

        chat_label = self.chat_label

        private_chat = self.private_chat

        status = self.status

        pairing_code = self.pairing_code

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        state_version = self.state_version

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        notification_status = self.notification_status

        notification_error = self.notification_error

        conversation_generation = self.conversation_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if actor_id is not UNSET:
            field_dict["actor_id"] = actor_id
        if chat_id is not UNSET:
            field_dict["chat_id"] = chat_id
        if actor_label is not UNSET:
            field_dict["actor_label"] = actor_label
        if chat_label is not UNSET:
            field_dict["chat_label"] = chat_label
        if private_chat is not UNSET:
            field_dict["private_chat"] = private_chat
        if status is not UNSET:
            field_dict["status"] = status
        if pairing_code is not UNSET:
            field_dict["pairing_code"] = pairing_code
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if notification_status is not UNSET:
            field_dict["notification_status"] = notification_status
        if notification_error is not UNSET:
            field_dict["notification_error"] = notification_error
        if conversation_generation is not UNSET:
            field_dict["conversation_generation"] = conversation_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        actor_id = d.pop("actor_id", UNSET)

        chat_id = d.pop("chat_id", UNSET)

        actor_label = d.pop("actor_label", UNSET)

        chat_label = d.pop("chat_label", UNSET)

        private_chat = d.pop("private_chat", UNSET)

        status = d.pop("status", UNSET)

        pairing_code = d.pop("pairing_code", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        state_version = d.pop("state_version", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        notification_status = d.pop("notification_status", UNSET)

        notification_error = d.pop("notification_error", UNSET)

        conversation_generation = d.pop("conversation_generation", UNSET)

        channel_access = cls(
            id=id,
            actor_id=actor_id,
            chat_id=chat_id,
            actor_label=actor_label,
            chat_label=chat_label,
            private_chat=private_chat,
            status=status,
            pairing_code=pairing_code,
            expires_at=expires_at,
            state_version=state_version,
            created_at=created_at,
            notification_status=notification_status,
            notification_error=notification_error,
            conversation_generation=conversation_generation,
        )

        channel_access.additional_properties = d
        return channel_access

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
