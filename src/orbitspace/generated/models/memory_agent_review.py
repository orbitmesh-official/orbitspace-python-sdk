from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_agent_review_evaluation import MemoryAgentReviewEvaluation
    from ..models.memory_agent_review_usage import MemoryAgentReviewUsage


T = TypeVar("T", bound="MemoryAgentReview")


@_attrs_define
class MemoryAgentReview:
    """
    Attributes:
        id (str | Unset):
        candidate_id (str | Unset):
        task_id (str | Unset):
        agent_id (str | Unset):
        authorized_by (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        allow_publication (bool | Unset):
        decision (str | Unset):
        evaluation (MemoryAgentReviewEvaluation | Unset):
        usage (MemoryAgentReviewUsage | Unset):
        error_code (str | Unset):
        deadline_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    candidate_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    authorized_by: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    allow_publication: bool | Unset = UNSET
    decision: str | Unset = UNSET
    evaluation: MemoryAgentReviewEvaluation | Unset = UNSET
    usage: MemoryAgentReviewUsage | Unset = UNSET
    error_code: str | Unset = UNSET
    deadline_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        candidate_id = self.candidate_id

        task_id = self.task_id

        agent_id = self.agent_id

        authorized_by = self.authorized_by

        status = self.status

        state_version = self.state_version

        allow_publication = self.allow_publication

        decision = self.decision

        evaluation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.evaluation, Unset):
            evaluation = self.evaluation.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        error_code = self.error_code

        deadline_at: str | Unset = UNSET
        if not isinstance(self.deadline_at, Unset):
            deadline_at = self.deadline_at.isoformat()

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
        if candidate_id is not UNSET:
            field_dict["candidate_id"] = candidate_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if authorized_by is not UNSET:
            field_dict["authorized_by"] = authorized_by
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if allow_publication is not UNSET:
            field_dict["allow_publication"] = allow_publication
        if decision is not UNSET:
            field_dict["decision"] = decision
        if evaluation is not UNSET:
            field_dict["evaluation"] = evaluation
        if usage is not UNSET:
            field_dict["usage"] = usage
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if deadline_at is not UNSET:
            field_dict["deadline_at"] = deadline_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_agent_review_evaluation import MemoryAgentReviewEvaluation
        from ..models.memory_agent_review_usage import MemoryAgentReviewUsage

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        candidate_id = d.pop("candidate_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        authorized_by = d.pop("authorized_by", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        allow_publication = d.pop("allow_publication", UNSET)

        decision = d.pop("decision", UNSET)

        _evaluation = d.pop("evaluation", UNSET)
        evaluation: MemoryAgentReviewEvaluation | Unset
        if isinstance(_evaluation, Unset):
            evaluation = UNSET
        else:
            evaluation = MemoryAgentReviewEvaluation.from_dict(_evaluation)

        _usage = d.pop("usage", UNSET)
        usage: MemoryAgentReviewUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = MemoryAgentReviewUsage.from_dict(_usage)

        error_code = d.pop("error_code", UNSET)

        _deadline_at = d.pop("deadline_at", UNSET)
        deadline_at: datetime.datetime | Unset
        if isinstance(_deadline_at, Unset):
            deadline_at = UNSET
        else:
            deadline_at = isoparse(_deadline_at)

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

        memory_agent_review = cls(
            id=id,
            candidate_id=candidate_id,
            task_id=task_id,
            agent_id=agent_id,
            authorized_by=authorized_by,
            status=status,
            state_version=state_version,
            allow_publication=allow_publication,
            decision=decision,
            evaluation=evaluation,
            usage=usage,
            error_code=error_code,
            deadline_at=deadline_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        memory_agent_review.additional_properties = d
        return memory_agent_review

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
