from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory import Memory


T = TypeVar("T", bound="MemorySearchResult")


@_attrs_define
class MemorySearchResult:
    """
    Attributes:
        memory (Memory | Unset):
        score (float | Unset):
        index_generation_id (str | Unset):
        match_offset_bytes (str | Unset):
        match_end_bytes (str | Unset):
        index_embedding_provider (str | Unset):
        index_embedding_model (str | Unset):
        index_embedding_dimensions (int | Unset):
    """

    memory: Memory | Unset = UNSET
    score: float | Unset = UNSET
    index_generation_id: str | Unset = UNSET
    match_offset_bytes: str | Unset = UNSET
    match_end_bytes: str | Unset = UNSET
    index_embedding_provider: str | Unset = UNSET
    index_embedding_model: str | Unset = UNSET
    index_embedding_dimensions: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        memory: dict[str, Any] | Unset = UNSET
        if not isinstance(self.memory, Unset):
            memory = self.memory.to_dict()

        score = self.score

        index_generation_id = self.index_generation_id

        match_offset_bytes = self.match_offset_bytes

        match_end_bytes = self.match_end_bytes

        index_embedding_provider = self.index_embedding_provider

        index_embedding_model = self.index_embedding_model

        index_embedding_dimensions = self.index_embedding_dimensions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if memory is not UNSET:
            field_dict["memory"] = memory
        if score is not UNSET:
            field_dict["score"] = score
        if index_generation_id is not UNSET:
            field_dict["index_generation_id"] = index_generation_id
        if match_offset_bytes is not UNSET:
            field_dict["match_offset_bytes"] = match_offset_bytes
        if match_end_bytes is not UNSET:
            field_dict["match_end_bytes"] = match_end_bytes
        if index_embedding_provider is not UNSET:
            field_dict["index_embedding_provider"] = index_embedding_provider
        if index_embedding_model is not UNSET:
            field_dict["index_embedding_model"] = index_embedding_model
        if index_embedding_dimensions is not UNSET:
            field_dict["index_embedding_dimensions"] = index_embedding_dimensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory import Memory

        d = dict(src_dict)
        _memory = d.pop("memory", UNSET)
        memory: Memory | Unset
        if isinstance(_memory, Unset):
            memory = UNSET
        else:
            memory = Memory.from_dict(_memory)

        score = d.pop("score", UNSET)

        index_generation_id = d.pop("index_generation_id", UNSET)

        match_offset_bytes = d.pop("match_offset_bytes", UNSET)

        match_end_bytes = d.pop("match_end_bytes", UNSET)

        index_embedding_provider = d.pop("index_embedding_provider", UNSET)

        index_embedding_model = d.pop("index_embedding_model", UNSET)

        index_embedding_dimensions = d.pop("index_embedding_dimensions", UNSET)

        memory_search_result = cls(
            memory=memory,
            score=score,
            index_generation_id=index_generation_id,
            match_offset_bytes=match_offset_bytes,
            match_end_bytes=match_end_bytes,
            index_embedding_provider=index_embedding_provider,
            index_embedding_model=index_embedding_model,
            index_embedding_dimensions=index_embedding_dimensions,
        )

        memory_search_result.additional_properties = d
        return memory_search_result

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
