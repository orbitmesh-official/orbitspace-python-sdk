from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_candidate import MemoryCandidate


T = TypeVar("T", bound="ListMemoryCandidatesResponse")


@_attrs_define
class ListMemoryCandidatesResponse:
    """
    Attributes:
        candidates (list[MemoryCandidate] | Unset):
        next_page_token (str | Unset):
    """

    candidates: list[MemoryCandidate] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        candidates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.candidates, Unset):
            candidates = []
            for candidates_item_data in self.candidates:
                candidates_item = candidates_item_data.to_dict()
                candidates.append(candidates_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if candidates is not UNSET:
            field_dict["candidates"] = candidates
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_candidate import MemoryCandidate

        d = dict(src_dict)
        _candidates = d.pop("candidates", UNSET)
        candidates: list[MemoryCandidate] | Unset = UNSET
        if _candidates is not UNSET:
            candidates = []
            for candidates_item_data in _candidates:
                candidates_item = MemoryCandidate.from_dict(candidates_item_data)

                candidates.append(candidates_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_memory_candidates_response = cls(
            candidates=candidates,
            next_page_token=next_page_token,
        )

        list_memory_candidates_response.additional_properties = d
        return list_memory_candidates_response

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
