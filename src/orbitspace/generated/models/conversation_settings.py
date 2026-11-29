from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConversationSettings")


@_attrs_define
class ConversationSettings:
    """
    Attributes:
        conversation_id (str | Unset):
        tenant_id (str | Unset):
        approval_mode (str | Unset):
        state_version (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        workspace_id (str | Unset): Set by the first Task or Goal and immutable for the Conversation.
    """

    conversation_id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    approval_mode: str | Unset = UNSET
    state_version: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    workspace_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conversation_id = self.conversation_id

        tenant_id = self.tenant_id

        approval_mode = self.approval_mode

        state_version = self.state_version

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if approval_mode is not UNSET:
            field_dict["approval_mode"] = approval_mode
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        conversation_id = d.pop("conversation_id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        approval_mode = d.pop("approval_mode", UNSET)

        state_version = d.pop("state_version", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        workspace_id = d.pop("workspace_id", UNSET)

        conversation_settings = cls(
            conversation_id=conversation_id,
            tenant_id=tenant_id,
            approval_mode=approval_mode,
            state_version=state_version,
            created_at=created_at,
            updated_at=updated_at,
            workspace_id=workspace_id,
        )

        conversation_settings.additional_properties = d
        return conversation_settings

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
