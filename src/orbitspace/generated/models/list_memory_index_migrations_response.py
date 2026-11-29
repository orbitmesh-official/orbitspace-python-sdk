from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_index_generation import MemoryIndexGeneration


T = TypeVar("T", bound="ListMemoryIndexMigrationsResponse")


@_attrs_define
class ListMemoryIndexMigrationsResponse:
    """
    Attributes:
        generations (list[MemoryIndexGeneration] | Unset):
        next_page_token (str | Unset):
    """

    generations: list[MemoryIndexGeneration] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        generations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.generations, Unset):
            generations = []
            for generations_item_data in self.generations:
                generations_item = generations_item_data.to_dict()
                generations.append(generations_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if generations is not UNSET:
            field_dict["generations"] = generations
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_index_generation import MemoryIndexGeneration

        d = dict(src_dict)
        _generations = d.pop("generations", UNSET)
        generations: list[MemoryIndexGeneration] | Unset = UNSET
        if _generations is not UNSET:
            generations = []
            for generations_item_data in _generations:
                generations_item = MemoryIndexGeneration.from_dict(
                    generations_item_data
                )

                generations.append(generations_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_memory_index_migrations_response = cls(
            generations=generations,
            next_page_token=next_page_token,
        )

        list_memory_index_migrations_response.additional_properties = d
        return list_memory_index_migrations_response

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
