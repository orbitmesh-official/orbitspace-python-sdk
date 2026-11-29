from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelContextComposition")


@_attrs_define
class ModelContextComposition:
    """Measured serialized request categories. These byte counts are not token
    estimates and media nodes are not mixed into the text categories.

       Attributes:
           request_bytes (str | Unset):
           history_bytes (str | Unset):
           media_bytes (str | Unset):
           media_items (str | Unset):
           protected_text_bytes (str | Unset):
           compactable_text_bytes (str | Unset):
           recent_text_bytes (str | Unset):
           tool_bytes (str | Unset):
    """

    request_bytes: str | Unset = UNSET
    history_bytes: str | Unset = UNSET
    media_bytes: str | Unset = UNSET
    media_items: str | Unset = UNSET
    protected_text_bytes: str | Unset = UNSET
    compactable_text_bytes: str | Unset = UNSET
    recent_text_bytes: str | Unset = UNSET
    tool_bytes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        request_bytes = self.request_bytes

        history_bytes = self.history_bytes

        media_bytes = self.media_bytes

        media_items = self.media_items

        protected_text_bytes = self.protected_text_bytes

        compactable_text_bytes = self.compactable_text_bytes

        recent_text_bytes = self.recent_text_bytes

        tool_bytes = self.tool_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if request_bytes is not UNSET:
            field_dict["request_bytes"] = request_bytes
        if history_bytes is not UNSET:
            field_dict["history_bytes"] = history_bytes
        if media_bytes is not UNSET:
            field_dict["media_bytes"] = media_bytes
        if media_items is not UNSET:
            field_dict["media_items"] = media_items
        if protected_text_bytes is not UNSET:
            field_dict["protected_text_bytes"] = protected_text_bytes
        if compactable_text_bytes is not UNSET:
            field_dict["compactable_text_bytes"] = compactable_text_bytes
        if recent_text_bytes is not UNSET:
            field_dict["recent_text_bytes"] = recent_text_bytes
        if tool_bytes is not UNSET:
            field_dict["tool_bytes"] = tool_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_bytes = d.pop("request_bytes", UNSET)

        history_bytes = d.pop("history_bytes", UNSET)

        media_bytes = d.pop("media_bytes", UNSET)

        media_items = d.pop("media_items", UNSET)

        protected_text_bytes = d.pop("protected_text_bytes", UNSET)

        compactable_text_bytes = d.pop("compactable_text_bytes", UNSET)

        recent_text_bytes = d.pop("recent_text_bytes", UNSET)

        tool_bytes = d.pop("tool_bytes", UNSET)

        model_context_composition = cls(
            request_bytes=request_bytes,
            history_bytes=history_bytes,
            media_bytes=media_bytes,
            media_items=media_items,
            protected_text_bytes=protected_text_bytes,
            compactable_text_bytes=compactable_text_bytes,
            recent_text_bytes=recent_text_bytes,
            tool_bytes=tool_bytes,
        )

        model_context_composition.additional_properties = d
        return model_context_composition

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
