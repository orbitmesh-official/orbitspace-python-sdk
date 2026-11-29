from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InspectAutomationChannelRequest")


@_attrs_define
class InspectAutomationChannelRequest:
    """
    Attributes:
        source_id (str | Unset):
        adapter_id (str | Unset):
        credential_ref (str | Unset):
        discover_chats (bool | Unset): Reads recent sender/chat metadata only while no webhook is installed.
             It neither confirms update offsets nor starts polling or Agent execution.
        callback_url (str | Unset):
        retrieve_verification (bool | Unset): Administrator-only bootstrap inspection. Does not return stored Secrets.
    """

    source_id: str | Unset = UNSET
    adapter_id: str | Unset = UNSET
    credential_ref: str | Unset = UNSET
    discover_chats: bool | Unset = UNSET
    callback_url: str | Unset = UNSET
    retrieve_verification: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        adapter_id = self.adapter_id

        credential_ref = self.credential_ref

        discover_chats = self.discover_chats

        callback_url = self.callback_url

        retrieve_verification = self.retrieve_verification

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if adapter_id is not UNSET:
            field_dict["adapter_id"] = adapter_id
        if credential_ref is not UNSET:
            field_dict["credential_ref"] = credential_ref
        if discover_chats is not UNSET:
            field_dict["discover_chats"] = discover_chats
        if callback_url is not UNSET:
            field_dict["callback_url"] = callback_url
        if retrieve_verification is not UNSET:
            field_dict["retrieve_verification"] = retrieve_verification

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        adapter_id = d.pop("adapter_id", UNSET)

        credential_ref = d.pop("credential_ref", UNSET)

        discover_chats = d.pop("discover_chats", UNSET)

        callback_url = d.pop("callback_url", UNSET)

        retrieve_verification = d.pop("retrieve_verification", UNSET)

        inspect_automation_channel_request = cls(
            source_id=source_id,
            adapter_id=adapter_id,
            credential_ref=credential_ref,
            discover_chats=discover_chats,
            callback_url=callback_url,
            retrieve_verification=retrieve_verification,
        )

        inspect_automation_channel_request.additional_properties = d
        return inspect_automation_channel_request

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
