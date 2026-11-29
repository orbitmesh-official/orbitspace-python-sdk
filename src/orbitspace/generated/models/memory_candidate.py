from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_candidate_completion_evidence import (
        MemoryCandidateCompletionEvidence,
    )
    from ..models.memory_candidate_extraction_usage import (
        MemoryCandidateExtractionUsage,
    )
    from ..models.memory_candidate_metadata import MemoryCandidateMetadata
    from ..models.memory_candidate_target import MemoryCandidateTarget
    from ..models.memory_source_reference import MemorySourceReference


T = TypeVar("T", bound="MemoryCandidate")


@_attrs_define
class MemoryCandidate:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        created_by (str | Unset):
        producer_agent_id (str | Unset):
        producer_task_id (str | Unset):
        operation (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        target (MemoryCandidateTarget | Unset):
        sources (list[MemorySourceReference] | Unset):
        content (str | Unset):
        metadata (MemoryCandidateMetadata | Unset):
        reason (str | Unset):
        content_digest (str | Unset):
        output_memory_id (str | Unset):
        reviewed_by (str | Unset):
        review_reason (str | Unset):
        reviewed_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        error_code (str | Unset):
        attempts (int | Unset):
        completion_evidence (MemoryCandidateCompletionEvidence | Unset): Service-derived source identities/digests,
            without source text or signed URLs.
        extraction_usage (MemoryCandidateExtractionUsage | Unset): Bytes and compute time are not token estimates. The
            v1 adapter calls no model.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    created_by: str | Unset = UNSET
    producer_agent_id: str | Unset = UNSET
    producer_task_id: str | Unset = UNSET
    operation: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    target: MemoryCandidateTarget | Unset = UNSET
    sources: list[MemorySourceReference] | Unset = UNSET
    content: str | Unset = UNSET
    metadata: MemoryCandidateMetadata | Unset = UNSET
    reason: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    output_memory_id: str | Unset = UNSET
    reviewed_by: str | Unset = UNSET
    review_reason: str | Unset = UNSET
    reviewed_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    error_code: str | Unset = UNSET
    attempts: int | Unset = UNSET
    completion_evidence: MemoryCandidateCompletionEvidence | Unset = UNSET
    extraction_usage: MemoryCandidateExtractionUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        created_by = self.created_by

        producer_agent_id = self.producer_agent_id

        producer_task_id = self.producer_task_id

        operation = self.operation

        status = self.status

        state_version = self.state_version

        target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target, Unset):
            target = self.target.to_dict()

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        content = self.content

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        reason = self.reason

        content_digest = self.content_digest

        output_memory_id = self.output_memory_id

        reviewed_by = self.reviewed_by

        review_reason = self.review_reason

        reviewed_at: str | Unset = UNSET
        if not isinstance(self.reviewed_at, Unset):
            reviewed_at = self.reviewed_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        error_code = self.error_code

        attempts = self.attempts

        completion_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.completion_evidence, Unset):
            completion_evidence = self.completion_evidence.to_dict()

        extraction_usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extraction_usage, Unset):
            extraction_usage = self.extraction_usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if producer_agent_id is not UNSET:
            field_dict["producer_agent_id"] = producer_agent_id
        if producer_task_id is not UNSET:
            field_dict["producer_task_id"] = producer_task_id
        if operation is not UNSET:
            field_dict["operation"] = operation
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if target is not UNSET:
            field_dict["target"] = target
        if sources is not UNSET:
            field_dict["sources"] = sources
        if content is not UNSET:
            field_dict["content"] = content
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if reason is not UNSET:
            field_dict["reason"] = reason
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if output_memory_id is not UNSET:
            field_dict["output_memory_id"] = output_memory_id
        if reviewed_by is not UNSET:
            field_dict["reviewed_by"] = reviewed_by
        if review_reason is not UNSET:
            field_dict["review_reason"] = review_reason
        if reviewed_at is not UNSET:
            field_dict["reviewed_at"] = reviewed_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if completion_evidence is not UNSET:
            field_dict["completion_evidence"] = completion_evidence
        if extraction_usage is not UNSET:
            field_dict["extraction_usage"] = extraction_usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_candidate_completion_evidence import (
            MemoryCandidateCompletionEvidence,
        )
        from ..models.memory_candidate_extraction_usage import (
            MemoryCandidateExtractionUsage,
        )
        from ..models.memory_candidate_metadata import MemoryCandidateMetadata
        from ..models.memory_candidate_target import MemoryCandidateTarget
        from ..models.memory_source_reference import MemorySourceReference

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        created_by = d.pop("created_by", UNSET)

        producer_agent_id = d.pop("producer_agent_id", UNSET)

        producer_task_id = d.pop("producer_task_id", UNSET)

        operation = d.pop("operation", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        _target = d.pop("target", UNSET)
        target: MemoryCandidateTarget | Unset
        if isinstance(_target, Unset):
            target = UNSET
        else:
            target = MemoryCandidateTarget.from_dict(_target)

        _sources = d.pop("sources", UNSET)
        sources: list[MemorySourceReference] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = MemorySourceReference.from_dict(sources_item_data)

                sources.append(sources_item)

        content = d.pop("content", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: MemoryCandidateMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = MemoryCandidateMetadata.from_dict(_metadata)

        reason = d.pop("reason", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        output_memory_id = d.pop("output_memory_id", UNSET)

        reviewed_by = d.pop("reviewed_by", UNSET)

        review_reason = d.pop("review_reason", UNSET)

        _reviewed_at = d.pop("reviewed_at", UNSET)
        reviewed_at: datetime.datetime | Unset
        if isinstance(_reviewed_at, Unset):
            reviewed_at = UNSET
        else:
            reviewed_at = isoparse(_reviewed_at)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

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

        error_code = d.pop("error_code", UNSET)

        attempts = d.pop("attempts", UNSET)

        _completion_evidence = d.pop("completion_evidence", UNSET)
        completion_evidence: MemoryCandidateCompletionEvidence | Unset
        if isinstance(_completion_evidence, Unset):
            completion_evidence = UNSET
        else:
            completion_evidence = MemoryCandidateCompletionEvidence.from_dict(
                _completion_evidence
            )

        _extraction_usage = d.pop("extraction_usage", UNSET)
        extraction_usage: MemoryCandidateExtractionUsage | Unset
        if isinstance(_extraction_usage, Unset):
            extraction_usage = UNSET
        else:
            extraction_usage = MemoryCandidateExtractionUsage.from_dict(
                _extraction_usage
            )

        memory_candidate = cls(
            id=id,
            tenant_id=tenant_id,
            created_by=created_by,
            producer_agent_id=producer_agent_id,
            producer_task_id=producer_task_id,
            operation=operation,
            status=status,
            state_version=state_version,
            target=target,
            sources=sources,
            content=content,
            metadata=metadata,
            reason=reason,
            content_digest=content_digest,
            output_memory_id=output_memory_id,
            reviewed_by=reviewed_by,
            review_reason=review_reason,
            reviewed_at=reviewed_at,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
            error_code=error_code,
            attempts=attempts,
            completion_evidence=completion_evidence,
            extraction_usage=extraction_usage,
        )

        memory_candidate.additional_properties = d
        return memory_candidate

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
