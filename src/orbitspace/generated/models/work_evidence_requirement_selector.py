from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WorkEvidenceRequirementSelector")


@_attrs_define
class WorkEvidenceRequirementSelector:
    """Kind-specific, bounded selector. V1 supports final-output min_bytes;
    Artifact kind/name/content_type/min_count; repository binding_id/key,
    path_globs/exclude_path_globs/min_changed_paths/require_commit/
    require_task_progress; and Tool Call
    kind/min_count.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        work_evidence_requirement_selector = cls()

        work_evidence_requirement_selector.additional_properties = d
        return work_evidence_requirement_selector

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
