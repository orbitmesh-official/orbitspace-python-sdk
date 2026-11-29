from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelContextCompactionAttempt")


@_attrs_define
class ModelContextCompactionAttempt:
    """Latest durable compaction attempt, including suppressed or failed attempts.

    Attributes:
        id (str | Unset):
        input_digest (str | Unset):
        source_digest (str | Unset):
        round_ (str | Unset):
        state (str | Unset):
        compaction_id (str | Unset):
    """

    id: str | Unset = UNSET
    input_digest: str | Unset = UNSET
    source_digest: str | Unset = UNSET
    round_: str | Unset = UNSET
    state: str | Unset = UNSET
    compaction_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        input_digest = self.input_digest

        source_digest = self.source_digest

        round_ = self.round_

        state = self.state

        compaction_id = self.compaction_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if input_digest is not UNSET:
            field_dict["input_digest"] = input_digest
        if source_digest is not UNSET:
            field_dict["source_digest"] = source_digest
        if round_ is not UNSET:
            field_dict["round"] = round_
        if state is not UNSET:
            field_dict["state"] = state
        if compaction_id is not UNSET:
            field_dict["compaction_id"] = compaction_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        input_digest = d.pop("input_digest", UNSET)

        source_digest = d.pop("source_digest", UNSET)

        round_ = d.pop("round", UNSET)

        state = d.pop("state", UNSET)

        compaction_id = d.pop("compaction_id", UNSET)

        model_context_compaction_attempt = cls(
            id=id,
            input_digest=input_digest,
            source_digest=source_digest,
            round_=round_,
            state=state,
            compaction_id=compaction_id,
        )

        model_context_compaction_attempt.additional_properties = d
        return model_context_compaction_attempt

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
