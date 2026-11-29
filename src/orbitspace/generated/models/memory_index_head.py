from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_embedding_recipe import MemoryEmbeddingRecipe


T = TypeVar("T", bound="MemoryIndexHead")


@_attrs_define
class MemoryIndexHead:
    """
    Attributes:
        generation_id (str | Unset): Empty selects the original record namespace. Switching is always explicit.
        state_version (str | Unset):
        active_recipe (MemoryEmbeddingRecipe | Unset):
        configured_recipe (MemoryEmbeddingRecipe | Unset):
        original_namespace_conflict (bool | Unset): An explicit migration is needed; active_recipe is absent for mixed
            originals.
    """

    generation_id: str | Unset = UNSET
    state_version: str | Unset = UNSET
    active_recipe: MemoryEmbeddingRecipe | Unset = UNSET
    configured_recipe: MemoryEmbeddingRecipe | Unset = UNSET
    original_namespace_conflict: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        generation_id = self.generation_id

        state_version = self.state_version

        active_recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.active_recipe, Unset):
            active_recipe = self.active_recipe.to_dict()

        configured_recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configured_recipe, Unset):
            configured_recipe = self.configured_recipe.to_dict()

        original_namespace_conflict = self.original_namespace_conflict

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if generation_id is not UNSET:
            field_dict["generation_id"] = generation_id
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if active_recipe is not UNSET:
            field_dict["active_recipe"] = active_recipe
        if configured_recipe is not UNSET:
            field_dict["configured_recipe"] = configured_recipe
        if original_namespace_conflict is not UNSET:
            field_dict["original_namespace_conflict"] = original_namespace_conflict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_embedding_recipe import MemoryEmbeddingRecipe

        d = dict(src_dict)
        generation_id = d.pop("generation_id", UNSET)

        state_version = d.pop("state_version", UNSET)

        _active_recipe = d.pop("active_recipe", UNSET)
        active_recipe: MemoryEmbeddingRecipe | Unset
        if isinstance(_active_recipe, Unset):
            active_recipe = UNSET
        else:
            active_recipe = MemoryEmbeddingRecipe.from_dict(_active_recipe)

        _configured_recipe = d.pop("configured_recipe", UNSET)
        configured_recipe: MemoryEmbeddingRecipe | Unset
        if isinstance(_configured_recipe, Unset):
            configured_recipe = UNSET
        else:
            configured_recipe = MemoryEmbeddingRecipe.from_dict(_configured_recipe)

        original_namespace_conflict = d.pop("original_namespace_conflict", UNSET)

        memory_index_head = cls(
            generation_id=generation_id,
            state_version=state_version,
            active_recipe=active_recipe,
            configured_recipe=configured_recipe,
            original_namespace_conflict=original_namespace_conflict,
        )

        memory_index_head.additional_properties = d
        return memory_index_head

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
