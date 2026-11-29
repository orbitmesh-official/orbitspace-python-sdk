from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_evidence_requirement_selector import (
        WorkEvidenceRequirementSelector,
    )
    from ..models.work_evidence_requirement_when_result import (
        WorkEvidenceRequirementWhenResult,
    )


T = TypeVar("T", bound="WorkEvidenceRequirement")


@_attrs_define
class WorkEvidenceRequirement:
    """
    Attributes:
        key (str | Unset): Stable caller-defined key used by evidence checks and UI projections.
        kind (str | Unset):
        required (bool | Unset):
        description (str | Unset):
        selector (WorkEvidenceRequirementSelector | Unset): Kind-specific, bounded selector. V1 supports final-output
            min_bytes;
             Artifact kind/name/content_type/min_count; repository binding_id/key,
             path_globs/exclude_path_globs/min_changed_paths/require_commit/
             require_task_progress; and Tool Call
             kind/min_count.
        deadline_model_round (int | Unset): Optional live progress deadline. At this model round the Runtime begins
             rejecting completion until the required evidence exists. V1 supports
             deadlines for repository_change evidence; 0 defers verification to Task
             completion.
        when_result (WorkEvidenceRequirementWhenResult | Unset): Optional bounded JSON Schema applied to the Task's
            normalized final
             response. This evidence requirement is evaluated only when the response
             matches the schema. Conditional requirements cannot declare live model
             round deadlines because their applicability is known only at completion.
    """

    key: str | Unset = UNSET
    kind: str | Unset = UNSET
    required: bool | Unset = UNSET
    description: str | Unset = UNSET
    selector: WorkEvidenceRequirementSelector | Unset = UNSET
    deadline_model_round: int | Unset = UNSET
    when_result: WorkEvidenceRequirementWhenResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        kind = self.kind

        required = self.required

        description = self.description

        selector: dict[str, Any] | Unset = UNSET
        if not isinstance(self.selector, Unset):
            selector = self.selector.to_dict()

        deadline_model_round = self.deadline_model_round

        when_result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.when_result, Unset):
            when_result = self.when_result.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if kind is not UNSET:
            field_dict["kind"] = kind
        if required is not UNSET:
            field_dict["required"] = required
        if description is not UNSET:
            field_dict["description"] = description
        if selector is not UNSET:
            field_dict["selector"] = selector
        if deadline_model_round is not UNSET:
            field_dict["deadline_model_round"] = deadline_model_round
        if when_result is not UNSET:
            field_dict["when_result"] = when_result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_evidence_requirement_selector import (
            WorkEvidenceRequirementSelector,
        )
        from ..models.work_evidence_requirement_when_result import (
            WorkEvidenceRequirementWhenResult,
        )

        d = dict(src_dict)
        key = d.pop("key", UNSET)

        kind = d.pop("kind", UNSET)

        required = d.pop("required", UNSET)

        description = d.pop("description", UNSET)

        _selector = d.pop("selector", UNSET)
        selector: WorkEvidenceRequirementSelector | Unset
        if isinstance(_selector, Unset):
            selector = UNSET
        else:
            selector = WorkEvidenceRequirementSelector.from_dict(_selector)

        deadline_model_round = d.pop("deadline_model_round", UNSET)

        _when_result = d.pop("when_result", UNSET)
        when_result: WorkEvidenceRequirementWhenResult | Unset
        if isinstance(_when_result, Unset):
            when_result = UNSET
        else:
            when_result = WorkEvidenceRequirementWhenResult.from_dict(_when_result)

        work_evidence_requirement = cls(
            key=key,
            kind=kind,
            required=required,
            description=description,
            selector=selector,
            deadline_model_round=deadline_model_round,
            when_result=when_result,
        )

        work_evidence_requirement.additional_properties = d
        return work_evidence_requirement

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
