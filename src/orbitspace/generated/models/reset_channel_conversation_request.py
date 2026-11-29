from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResetChannelConversationRequest")


@_attrs_define
class ResetChannelConversationRequest:
    """
    Attributes:
        source_id (str | Unset):
        id (str | Unset):
        expected_state_version (str | Unset):
        expected_conversation_generation (str | Unset):
    """

    source_id: str | Unset = UNSET
    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    expected_conversation_generation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        id = self.id

        expected_state_version = self.expected_state_version

        expected_conversation_generation = self.expected_conversation_generation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if expected_conversation_generation is not UNSET:
            field_dict["expected_conversation_generation"] = (
                expected_conversation_generation
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        expected_conversation_generation = d.pop(
            "expected_conversation_generation", UNSET
        )

        reset_channel_conversation_request = cls(
            source_id=source_id,
            id=id,
            expected_state_version=expected_state_version,
            expected_conversation_generation=expected_conversation_generation,
        )

        reset_channel_conversation_request.additional_properties = d
        return reset_channel_conversation_request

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
