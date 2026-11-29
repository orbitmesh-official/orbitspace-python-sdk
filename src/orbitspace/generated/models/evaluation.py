from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evaluation_result import EvaluationResult


T = TypeVar("T", bound="Evaluation")


@_attrs_define
class Evaluation:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        goal_id (str | Unset):
        iteration_id (str | Unset):
        release_id (str | Unset):
        evaluator_binding_id (str | Unset):
        evaluator_agent_version_id (str | Unset):
        evaluator_environment_version_id (str | Unset):
        task_id (str | Unset):
        status (str | Unset):
        score (float | Unset):
        summary (str | Unset):
        result (EvaluationResult | Unset):
        evidence_artifact_ids (list[str] | Unset):
        state_version (str | Unset):
        finished_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    iteration_id: str | Unset = UNSET
    release_id: str | Unset = UNSET
    evaluator_binding_id: str | Unset = UNSET
    evaluator_agent_version_id: str | Unset = UNSET
    evaluator_environment_version_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    status: str | Unset = UNSET
    score: float | Unset = UNSET
    summary: str | Unset = UNSET
    result: EvaluationResult | Unset = UNSET
    evidence_artifact_ids: list[str] | Unset = UNSET
    state_version: str | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        goal_id = self.goal_id

        iteration_id = self.iteration_id

        release_id = self.release_id

        evaluator_binding_id = self.evaluator_binding_id

        evaluator_agent_version_id = self.evaluator_agent_version_id

        evaluator_environment_version_id = self.evaluator_environment_version_id

        task_id = self.task_id

        status = self.status

        score = self.score

        summary = self.summary

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        evidence_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.evidence_artifact_ids, Unset):
            evidence_artifact_ids = self.evidence_artifact_ids

        state_version = self.state_version

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if iteration_id is not UNSET:
            field_dict["iteration_id"] = iteration_id
        if release_id is not UNSET:
            field_dict["release_id"] = release_id
        if evaluator_binding_id is not UNSET:
            field_dict["evaluator_binding_id"] = evaluator_binding_id
        if evaluator_agent_version_id is not UNSET:
            field_dict["evaluator_agent_version_id"] = evaluator_agent_version_id
        if evaluator_environment_version_id is not UNSET:
            field_dict["evaluator_environment_version_id"] = (
                evaluator_environment_version_id
            )
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if status is not UNSET:
            field_dict["status"] = status
        if score is not UNSET:
            field_dict["score"] = score
        if summary is not UNSET:
            field_dict["summary"] = summary
        if result is not UNSET:
            field_dict["result"] = result
        if evidence_artifact_ids is not UNSET:
            field_dict["evidence_artifact_ids"] = evidence_artifact_ids
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluation_result import EvaluationResult

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        iteration_id = d.pop("iteration_id", UNSET)

        release_id = d.pop("release_id", UNSET)

        evaluator_binding_id = d.pop("evaluator_binding_id", UNSET)

        evaluator_agent_version_id = d.pop("evaluator_agent_version_id", UNSET)

        evaluator_environment_version_id = d.pop(
            "evaluator_environment_version_id", UNSET
        )

        task_id = d.pop("task_id", UNSET)

        status = d.pop("status", UNSET)

        score = d.pop("score", UNSET)

        summary = d.pop("summary", UNSET)

        _result = d.pop("result", UNSET)
        result: EvaluationResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = EvaluationResult.from_dict(_result)

        evidence_artifact_ids = cast(list[str], d.pop("evidence_artifact_ids", UNSET))

        state_version = d.pop("state_version", UNSET)

        _finished_at = d.pop("finished_at", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = isoparse(_finished_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        evaluation = cls(
            id=id,
            tenant_id=tenant_id,
            goal_id=goal_id,
            iteration_id=iteration_id,
            release_id=release_id,
            evaluator_binding_id=evaluator_binding_id,
            evaluator_agent_version_id=evaluator_agent_version_id,
            evaluator_environment_version_id=evaluator_environment_version_id,
            task_id=task_id,
            status=status,
            score=score,
            summary=summary,
            result=result,
            evidence_artifact_ids=evidence_artifact_ids,
            state_version=state_version,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        evaluation.additional_properties = d
        return evaluation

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
