from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegisterRemoteA2AAgentRequest")


@_attrs_define
class RegisterRemoteA2AAgentRequest:
    """
    Attributes:
        card_url (str | Unset):
        credential_reference (str | Unset):
        require_signed_card (bool | Unset):
    """

    card_url: str | Unset = UNSET
    credential_reference: str | Unset = UNSET
    require_signed_card: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_url = self.card_url

        credential_reference = self.credential_reference

        require_signed_card = self.require_signed_card

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_url is not UNSET:
            field_dict["card_url"] = card_url
        if credential_reference is not UNSET:
            field_dict["credential_reference"] = credential_reference
        if require_signed_card is not UNSET:
            field_dict["require_signed_card"] = require_signed_card

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_url = d.pop("card_url", UNSET)

        credential_reference = d.pop("credential_reference", UNSET)

        require_signed_card = d.pop("require_signed_card", UNSET)

        register_remote_a2a_agent_request = cls(
            card_url=card_url,
            credential_reference=credential_reference,
            require_signed_card=require_signed_card,
        )

        register_remote_a2a_agent_request.additional_properties = d
        return register_remote_a2a_agent_request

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
