from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_embedding_recipe import MemoryEmbeddingRecipe


T = TypeVar("T", bound="CreateMemoryIndexMigrationRequest")


@_attrs_define
class CreateMemoryIndexMigrationRequest:
    """
    Attributes:
        recipe (MemoryEmbeddingRecipe | Unset):
        idempotency_key (str | Unset):
    """

    recipe: MemoryEmbeddingRecipe | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipe, Unset):
            recipe = self.recipe.to_dict()

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if recipe is not UNSET:
            field_dict["recipe"] = recipe
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_embedding_recipe import MemoryEmbeddingRecipe

        d = dict(src_dict)
        _recipe = d.pop("recipe", UNSET)
        recipe: MemoryEmbeddingRecipe | Unset
        if isinstance(_recipe, Unset):
            recipe = UNSET
        else:
            recipe = MemoryEmbeddingRecipe.from_dict(_recipe)

        idempotency_key = d.pop("idempotency_key", UNSET)

        create_memory_index_migration_request = cls(
            recipe=recipe,
            idempotency_key=idempotency_key,
        )

        create_memory_index_migration_request.additional_properties = d
        return create_memory_index_migration_request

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
