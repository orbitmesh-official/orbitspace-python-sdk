from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_contract_result_schema import WorkContractResultSchema
    from ..models.work_evidence_requirement import WorkEvidenceRequirement


T = TypeVar("T", bound="WorkContract")


@_attrs_define
class WorkContract:
    """
    Attributes:
        schema_version (str | Unset): Must be orbitspace.work-contract/v1 when supplied by a caller.
        objective (str | Unset):
        constraints (list[str] | Unset):
        deliverables (list[str] | Unset):
        result_schema (WorkContractResultSchema | Unset): Schema for the complete final response. result_contract
            remains a
             backwards-compatible alias and must match when both are supplied.
        evidence_requirements (list[WorkEvidenceRequirement] | Unset):
        completion_mode (str | Unset):
    """

    schema_version: str | Unset = UNSET
    objective: str | Unset = UNSET
    constraints: list[str] | Unset = UNSET
    deliverables: list[str] | Unset = UNSET
    result_schema: WorkContractResultSchema | Unset = UNSET
    evidence_requirements: list[WorkEvidenceRequirement] | Unset = UNSET
    completion_mode: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        objective = self.objective

        constraints: list[str] | Unset = UNSET
        if not isinstance(self.constraints, Unset):
            constraints = self.constraints

        deliverables: list[str] | Unset = UNSET
        if not isinstance(self.deliverables, Unset):
            deliverables = self.deliverables

        result_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result_schema, Unset):
            result_schema = self.result_schema.to_dict()

        evidence_requirements: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.evidence_requirements, Unset):
            evidence_requirements = []
            for evidence_requirements_item_data in self.evidence_requirements:
                evidence_requirements_item = evidence_requirements_item_data.to_dict()
                evidence_requirements.append(evidence_requirements_item)

        completion_mode = self.completion_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if objective is not UNSET:
            field_dict["objective"] = objective
        if constraints is not UNSET:
            field_dict["constraints"] = constraints
        if deliverables is not UNSET:
            field_dict["deliverables"] = deliverables
        if result_schema is not UNSET:
            field_dict["result_schema"] = result_schema
        if evidence_requirements is not UNSET:
            field_dict["evidence_requirements"] = evidence_requirements
        if completion_mode is not UNSET:
            field_dict["completion_mode"] = completion_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_contract_result_schema import WorkContractResultSchema
        from ..models.work_evidence_requirement import WorkEvidenceRequirement

        d = dict(src_dict)
        schema_version = d.pop("schema_version", UNSET)

        objective = d.pop("objective", UNSET)

        constraints = cast(list[str], d.pop("constraints", UNSET))

        deliverables = cast(list[str], d.pop("deliverables", UNSET))

        _result_schema = d.pop("result_schema", UNSET)
        result_schema: WorkContractResultSchema | Unset
        if isinstance(_result_schema, Unset):
            result_schema = UNSET
        else:
            result_schema = WorkContractResultSchema.from_dict(_result_schema)

        _evidence_requirements = d.pop("evidence_requirements", UNSET)
        evidence_requirements: list[WorkEvidenceRequirement] | Unset = UNSET
        if _evidence_requirements is not UNSET:
            evidence_requirements = []
            for evidence_requirements_item_data in _evidence_requirements:
                evidence_requirements_item = WorkEvidenceRequirement.from_dict(
                    evidence_requirements_item_data
                )

                evidence_requirements.append(evidence_requirements_item)

        completion_mode = d.pop("completion_mode", UNSET)

        work_contract = cls(
            schema_version=schema_version,
            objective=objective,
            constraints=constraints,
            deliverables=deliverables,
            result_schema=result_schema,
            evidence_requirements=evidence_requirements,
            completion_mode=completion_mode,
        )

        work_contract.additional_properties = d
        return work_contract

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
