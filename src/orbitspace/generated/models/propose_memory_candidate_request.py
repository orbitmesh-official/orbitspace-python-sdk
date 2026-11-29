from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_candidate_target import MemoryCandidateTarget
    from ..models.memory_execution import MemoryExecution
    from ..models.memory_source_reference import MemorySourceReference
    from ..models.propose_memory_candidate_request_metadata import (
        ProposeMemoryCandidateRequestMetadata,
    )


T = TypeVar("T", bound="ProposeMemoryCandidateRequest")


@_attrs_define
class ProposeMemoryCandidateRequest:
    """
    Attributes:
        sources (list[MemorySourceReference] | Unset):
        target (MemoryCandidateTarget | Unset):
        content (str | Unset):
        metadata (ProposeMemoryCandidateRequestMetadata | Unset):
        reason (str | Unset):
        idempotency_key (str | Unset):
        expires_at (datetime.datetime | Unset):
        execution (MemoryExecution | Unset): Worker calls require a currently leased Run owned by the credential
            identity.
             This context is transport data, never model-chosen tool arguments.
    """

    sources: list[MemorySourceReference] | Unset = UNSET
    target: MemoryCandidateTarget | Unset = UNSET
    content: str | Unset = UNSET
    metadata: ProposeMemoryCandidateRequestMetadata | Unset = UNSET
    reason: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    execution: MemoryExecution | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target, Unset):
            target = self.target.to_dict()

        content = self.content

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        reason = self.reason

        idempotency_key = self.idempotency_key

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        execution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution, Unset):
            execution = self.execution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sources is not UNSET:
            field_dict["sources"] = sources
        if target is not UNSET:
            field_dict["target"] = target
        if content is not UNSET:
            field_dict["content"] = content
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if reason is not UNSET:
            field_dict["reason"] = reason
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if execution is not UNSET:
            field_dict["execution"] = execution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_candidate_target import MemoryCandidateTarget
        from ..models.memory_execution import MemoryExecution
        from ..models.memory_source_reference import MemorySourceReference
        from ..models.propose_memory_candidate_request_metadata import (
            ProposeMemoryCandidateRequestMetadata,
        )

        d = dict(src_dict)
        _sources = d.pop("sources", UNSET)
        sources: list[MemorySourceReference] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = MemorySourceReference.from_dict(sources_item_data)

                sources.append(sources_item)

        _target = d.pop("target", UNSET)
        target: MemoryCandidateTarget | Unset
        if isinstance(_target, Unset):
            target = UNSET
        else:
            target = MemoryCandidateTarget.from_dict(_target)

        content = d.pop("content", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: ProposeMemoryCandidateRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = ProposeMemoryCandidateRequestMetadata.from_dict(_metadata)

        reason = d.pop("reason", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        _execution = d.pop("execution", UNSET)
        execution: MemoryExecution | Unset
        if isinstance(_execution, Unset):
            execution = UNSET
        else:
            execution = MemoryExecution.from_dict(_execution)

        propose_memory_candidate_request = cls(
            sources=sources,
            target=target,
            content=content,
            metadata=metadata,
            reason=reason,
            idempotency_key=idempotency_key,
            expires_at=expires_at,
            execution=execution,
        )

        propose_memory_candidate_request.additional_properties = d
        return propose_memory_candidate_request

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
