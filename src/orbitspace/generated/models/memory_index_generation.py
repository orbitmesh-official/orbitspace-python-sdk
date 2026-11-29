from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_embedding_recipe import MemoryEmbeddingRecipe


T = TypeVar("T", bound="MemoryIndexGeneration")


@_attrs_define
class MemoryIndexGeneration:
    """
    Attributes:
        id (str | Unset):
        recipe (MemoryEmbeddingRecipe | Unset):
        status (str | Unset):
        pending (str | Unset):
        running (str | Unset):
        done (str | Unset):
        failed (str | Unset):
        active (bool | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    recipe: MemoryEmbeddingRecipe | Unset = UNSET
    status: str | Unset = UNSET
    pending: str | Unset = UNSET
    running: str | Unset = UNSET
    done: str | Unset = UNSET
    failed: str | Unset = UNSET
    active: bool | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipe, Unset):
            recipe = self.recipe.to_dict()

        status = self.status

        pending = self.pending

        running = self.running

        done = self.done

        failed = self.failed

        active = self.active

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if recipe is not UNSET:
            field_dict["recipe"] = recipe
        if status is not UNSET:
            field_dict["status"] = status
        if pending is not UNSET:
            field_dict["pending"] = pending
        if running is not UNSET:
            field_dict["running"] = running
        if done is not UNSET:
            field_dict["done"] = done
        if failed is not UNSET:
            field_dict["failed"] = failed
        if active is not UNSET:
            field_dict["active"] = active
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_embedding_recipe import MemoryEmbeddingRecipe

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _recipe = d.pop("recipe", UNSET)
        recipe: MemoryEmbeddingRecipe | Unset
        if isinstance(_recipe, Unset):
            recipe = UNSET
        else:
            recipe = MemoryEmbeddingRecipe.from_dict(_recipe)

        status = d.pop("status", UNSET)

        pending = d.pop("pending", UNSET)

        running = d.pop("running", UNSET)

        done = d.pop("done", UNSET)

        failed = d.pop("failed", UNSET)

        active = d.pop("active", UNSET)

        created_by = d.pop("created_by", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        memory_index_generation = cls(
            id=id,
            recipe=recipe,
            status=status,
            pending=pending,
            running=running,
            done=done,
            failed=failed,
            active=active,
            created_by=created_by,
            created_at=created_at,
        )

        memory_index_generation.additional_properties = d
        return memory_index_generation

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
