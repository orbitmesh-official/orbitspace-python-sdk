from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_execution import MemoryExecution
    from ..models.memory_provenance import MemoryProvenance
    from ..models.revise_memory_request_metadata import ReviseMemoryRequestMetadata


T = TypeVar("T", bound="ReviseMemoryRequest")


@_attrs_define
class ReviseMemoryRequest:
    """
    Attributes:
        id (str | Unset):
        expected_revision (str | Unset):
        content (str | Unset):
        metadata (ReviseMemoryRequestMetadata | Unset):
        provenance (MemoryProvenance | Unset):
        consent_basis (str | Unset):
        reason (str | Unset):
        idempotency_key (str | Unset):
        execution (MemoryExecution | Unset): Worker calls require a currently leased Run owned by the credential
            identity.
             This context is transport data, never model-chosen tool arguments.
    """

    id: str | Unset = UNSET
    expected_revision: str | Unset = UNSET
    content: str | Unset = UNSET
    metadata: ReviseMemoryRequestMetadata | Unset = UNSET
    provenance: MemoryProvenance | Unset = UNSET
    consent_basis: str | Unset = UNSET
    reason: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    execution: MemoryExecution | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_revision = self.expected_revision

        content = self.content

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        provenance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provenance, Unset):
            provenance = self.provenance.to_dict()

        consent_basis = self.consent_basis

        reason = self.reason

        idempotency_key = self.idempotency_key

        execution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution, Unset):
            execution = self.execution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_revision is not UNSET:
            field_dict["expected_revision"] = expected_revision
        if content is not UNSET:
            field_dict["content"] = content
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if provenance is not UNSET:
            field_dict["provenance"] = provenance
        if consent_basis is not UNSET:
            field_dict["consent_basis"] = consent_basis
        if reason is not UNSET:
            field_dict["reason"] = reason
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if execution is not UNSET:
            field_dict["execution"] = execution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_execution import MemoryExecution
        from ..models.memory_provenance import MemoryProvenance
        from ..models.revise_memory_request_metadata import ReviseMemoryRequestMetadata

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_revision = d.pop("expected_revision", UNSET)

        content = d.pop("content", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: ReviseMemoryRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = ReviseMemoryRequestMetadata.from_dict(_metadata)

        _provenance = d.pop("provenance", UNSET)
        provenance: MemoryProvenance | Unset
        if isinstance(_provenance, Unset):
            provenance = UNSET
        else:
            provenance = MemoryProvenance.from_dict(_provenance)

        consent_basis = d.pop("consent_basis", UNSET)

        reason = d.pop("reason", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        _execution = d.pop("execution", UNSET)
        execution: MemoryExecution | Unset
        if isinstance(_execution, Unset):
            execution = UNSET
        else:
            execution = MemoryExecution.from_dict(_execution)

        revise_memory_request = cls(
            id=id,
            expected_revision=expected_revision,
            content=content,
            metadata=metadata,
            provenance=provenance,
            consent_basis=consent_basis,
            reason=reason,
            idempotency_key=idempotency_key,
            execution=execution,
        )

        revise_memory_request.additional_properties = d
        return revise_memory_request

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
