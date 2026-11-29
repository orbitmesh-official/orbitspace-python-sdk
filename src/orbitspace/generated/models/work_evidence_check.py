from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkEvidenceCheck")


@_attrs_define
class WorkEvidenceCheck:
    """
    Attributes:
        key (str | Unset):
        kind (str | Unset):
        required (bool | Unset):
        passed (bool | Unset):
        matched_count (str | Unset):
        summary (str | Unset):
        description (str | Unset):
    """

    key: str | Unset = UNSET
    kind: str | Unset = UNSET
    required: bool | Unset = UNSET
    passed: bool | Unset = UNSET
    matched_count: str | Unset = UNSET
    summary: str | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        kind = self.kind

        required = self.required

        passed = self.passed

        matched_count = self.matched_count

        summary = self.summary

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if kind is not UNSET:
            field_dict["kind"] = kind
        if required is not UNSET:
            field_dict["required"] = required
        if passed is not UNSET:
            field_dict["passed"] = passed
        if matched_count is not UNSET:
            field_dict["matched_count"] = matched_count
        if summary is not UNSET:
            field_dict["summary"] = summary
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        kind = d.pop("kind", UNSET)

        required = d.pop("required", UNSET)

        passed = d.pop("passed", UNSET)

        matched_count = d.pop("matched_count", UNSET)

        summary = d.pop("summary", UNSET)

        description = d.pop("description", UNSET)

        work_evidence_check = cls(
            key=key,
            kind=kind,
            required=required,
            passed=passed,
            matched_count=matched_count,
            summary=summary,
            description=description,
        )

        work_evidence_check.additional_properties = d
        return work_evidence_check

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
