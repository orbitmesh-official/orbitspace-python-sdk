from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelCatalogEntry")


@_attrs_define
class ModelCatalogEntry:
    """
    Attributes:
        id (str | Unset):
        display_name (str | Unset):
        description (str | Unset):
        reasoning_efforts (list[str] | Unset):
        default_reasoning_effort (str | Unset):
        reasoning (bool | Unset):
        thinking_format (str | Unset):
        thinking_can_disable (bool | Unset):
        context_window (str | Unset):
        max_output_tokens (str | Unset):
        is_default (bool | Unset):
    """

    id: str | Unset = UNSET
    display_name: str | Unset = UNSET
    description: str | Unset = UNSET
    reasoning_efforts: list[str] | Unset = UNSET
    default_reasoning_effort: str | Unset = UNSET
    reasoning: bool | Unset = UNSET
    thinking_format: str | Unset = UNSET
    thinking_can_disable: bool | Unset = UNSET
    context_window: str | Unset = UNSET
    max_output_tokens: str | Unset = UNSET
    is_default: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        description = self.description

        reasoning_efforts: list[str] | Unset = UNSET
        if not isinstance(self.reasoning_efforts, Unset):
            reasoning_efforts = self.reasoning_efforts

        default_reasoning_effort = self.default_reasoning_effort

        reasoning = self.reasoning

        thinking_format = self.thinking_format

        thinking_can_disable = self.thinking_can_disable

        context_window = self.context_window

        max_output_tokens = self.max_output_tokens

        is_default = self.is_default

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if description is not UNSET:
            field_dict["description"] = description
        if reasoning_efforts is not UNSET:
            field_dict["reasoning_efforts"] = reasoning_efforts
        if default_reasoning_effort is not UNSET:
            field_dict["default_reasoning_effort"] = default_reasoning_effort
        if reasoning is not UNSET:
            field_dict["reasoning"] = reasoning
        if thinking_format is not UNSET:
            field_dict["thinking_format"] = thinking_format
        if thinking_can_disable is not UNSET:
            field_dict["thinking_can_disable"] = thinking_can_disable
        if context_window is not UNSET:
            field_dict["context_window"] = context_window
        if max_output_tokens is not UNSET:
            field_dict["max_output_tokens"] = max_output_tokens
        if is_default is not UNSET:
            field_dict["is_default"] = is_default

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        display_name = d.pop("display_name", UNSET)

        description = d.pop("description", UNSET)

        reasoning_efforts = cast(list[str], d.pop("reasoning_efforts", UNSET))

        default_reasoning_effort = d.pop("default_reasoning_effort", UNSET)

        reasoning = d.pop("reasoning", UNSET)

        thinking_format = d.pop("thinking_format", UNSET)

        thinking_can_disable = d.pop("thinking_can_disable", UNSET)

        context_window = d.pop("context_window", UNSET)

        max_output_tokens = d.pop("max_output_tokens", UNSET)

        is_default = d.pop("is_default", UNSET)

        model_catalog_entry = cls(
            id=id,
            display_name=display_name,
            description=description,
            reasoning_efforts=reasoning_efforts,
            default_reasoning_effort=default_reasoning_effort,
            reasoning=reasoning,
            thinking_format=thinking_format,
            thinking_can_disable=thinking_can_disable,
            context_window=context_window,
            max_output_tokens=max_output_tokens,
            is_default=is_default,
        )

        model_catalog_entry.additional_properties = d
        return model_catalog_entry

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
