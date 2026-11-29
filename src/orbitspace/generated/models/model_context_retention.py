from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelContextRetention")


@_attrs_define
class ModelContextRetention:
    """Most recent bounded retention decision used by the context engine.

    Attributes:
        items (str | Unset):
        text_bytes (str | Unset):
        text_budget_bytes (str | Unset):
        estimated_text_tokens (str | Unset):
        token_budget (str | Unset):
        tokens_reported (bool | Unset):
        token_source (str | Unset):
        indivisible_floor_exceeds_budget (bool | Unset):
    """

    items: str | Unset = UNSET
    text_bytes: str | Unset = UNSET
    text_budget_bytes: str | Unset = UNSET
    estimated_text_tokens: str | Unset = UNSET
    token_budget: str | Unset = UNSET
    tokens_reported: bool | Unset = UNSET
    token_source: str | Unset = UNSET
    indivisible_floor_exceeds_budget: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = self.items

        text_bytes = self.text_bytes

        text_budget_bytes = self.text_budget_bytes

        estimated_text_tokens = self.estimated_text_tokens

        token_budget = self.token_budget

        tokens_reported = self.tokens_reported

        token_source = self.token_source

        indivisible_floor_exceeds_budget = self.indivisible_floor_exceeds_budget

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if text_bytes is not UNSET:
            field_dict["text_bytes"] = text_bytes
        if text_budget_bytes is not UNSET:
            field_dict["text_budget_bytes"] = text_budget_bytes
        if estimated_text_tokens is not UNSET:
            field_dict["estimated_text_tokens"] = estimated_text_tokens
        if token_budget is not UNSET:
            field_dict["token_budget"] = token_budget
        if tokens_reported is not UNSET:
            field_dict["tokens_reported"] = tokens_reported
        if token_source is not UNSET:
            field_dict["token_source"] = token_source
        if indivisible_floor_exceeds_budget is not UNSET:
            field_dict["indivisible_floor_exceeds_budget"] = (
                indivisible_floor_exceeds_budget
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        items = d.pop("items", UNSET)

        text_bytes = d.pop("text_bytes", UNSET)

        text_budget_bytes = d.pop("text_budget_bytes", UNSET)

        estimated_text_tokens = d.pop("estimated_text_tokens", UNSET)

        token_budget = d.pop("token_budget", UNSET)

        tokens_reported = d.pop("tokens_reported", UNSET)

        token_source = d.pop("token_source", UNSET)

        indivisible_floor_exceeds_budget = d.pop(
            "indivisible_floor_exceeds_budget", UNSET
        )

        model_context_retention = cls(
            items=items,
            text_bytes=text_bytes,
            text_budget_bytes=text_budget_bytes,
            estimated_text_tokens=estimated_text_tokens,
            token_budget=token_budget,
            tokens_reported=tokens_reported,
            token_source=token_source,
            indivisible_floor_exceeds_budget=indivisible_floor_exceeds_budget,
        )

        model_context_retention.additional_properties = d
        return model_context_retention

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
