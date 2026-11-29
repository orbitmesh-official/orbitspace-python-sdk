from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_metadata import MemoryMetadata
    from ..models.memory_provenance import MemoryProvenance


T = TypeVar("T", bound="Memory")


@_attrs_define
class Memory:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        scope (str | Unset):
        agent_id (str | Unset):
        workspace_id (str | Unset):
        task_id (str | Unset):
        kind (str | Unset):
        content (str | Unset):
        metadata (MemoryMetadata | Unset):
        provenance (MemoryProvenance | Unset):
        consent_basis (str | Unset):
        safety_status (str | Unset):
        safety_reasons (list[str] | Unset):
        embedding_provider (str | Unset):
        embedding_model (str | Unset):
        retention_until (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        policy_scope_id (str | Unset):
        content_digest (str | Unset):
        embedding_dimensions (int | Unset):
        revision_series_id (str | Unset):
        revision (str | Unset):
        previous_memory_id (str | Unset):
        revision_reason (str | Unset):
        superseded_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    scope: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    content: str | Unset = UNSET
    metadata: MemoryMetadata | Unset = UNSET
    provenance: MemoryProvenance | Unset = UNSET
    consent_basis: str | Unset = UNSET
    safety_status: str | Unset = UNSET
    safety_reasons: list[str] | Unset = UNSET
    embedding_provider: str | Unset = UNSET
    embedding_model: str | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    embedding_dimensions: int | Unset = UNSET
    revision_series_id: str | Unset = UNSET
    revision: str | Unset = UNSET
    previous_memory_id: str | Unset = UNSET
    revision_reason: str | Unset = UNSET
    superseded_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        scope = self.scope

        agent_id = self.agent_id

        workspace_id = self.workspace_id

        task_id = self.task_id

        kind = self.kind

        content = self.content

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        provenance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provenance, Unset):
            provenance = self.provenance.to_dict()

        consent_basis = self.consent_basis

        safety_status = self.safety_status

        safety_reasons: list[str] | Unset = UNSET
        if not isinstance(self.safety_reasons, Unset):
            safety_reasons = self.safety_reasons

        embedding_provider = self.embedding_provider

        embedding_model = self.embedding_model

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        policy_scope_id = self.policy_scope_id

        content_digest = self.content_digest

        embedding_dimensions = self.embedding_dimensions

        revision_series_id = self.revision_series_id

        revision = self.revision

        previous_memory_id = self.previous_memory_id

        revision_reason = self.revision_reason

        superseded_at: str | Unset = UNSET
        if not isinstance(self.superseded_at, Unset):
            superseded_at = self.superseded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if content is not UNSET:
            field_dict["content"] = content
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if provenance is not UNSET:
            field_dict["provenance"] = provenance
        if consent_basis is not UNSET:
            field_dict["consent_basis"] = consent_basis
        if safety_status is not UNSET:
            field_dict["safety_status"] = safety_status
        if safety_reasons is not UNSET:
            field_dict["safety_reasons"] = safety_reasons
        if embedding_provider is not UNSET:
            field_dict["embedding_provider"] = embedding_provider
        if embedding_model is not UNSET:
            field_dict["embedding_model"] = embedding_model
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if embedding_dimensions is not UNSET:
            field_dict["embedding_dimensions"] = embedding_dimensions
        if revision_series_id is not UNSET:
            field_dict["revision_series_id"] = revision_series_id
        if revision is not UNSET:
            field_dict["revision"] = revision
        if previous_memory_id is not UNSET:
            field_dict["previous_memory_id"] = previous_memory_id
        if revision_reason is not UNSET:
            field_dict["revision_reason"] = revision_reason
        if superseded_at is not UNSET:
            field_dict["superseded_at"] = superseded_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_metadata import MemoryMetadata
        from ..models.memory_provenance import MemoryProvenance

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        scope = d.pop("scope", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        kind = d.pop("kind", UNSET)

        content = d.pop("content", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: MemoryMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = MemoryMetadata.from_dict(_metadata)

        _provenance = d.pop("provenance", UNSET)
        provenance: MemoryProvenance | Unset
        if isinstance(_provenance, Unset):
            provenance = UNSET
        else:
            provenance = MemoryProvenance.from_dict(_provenance)

        consent_basis = d.pop("consent_basis", UNSET)

        safety_status = d.pop("safety_status", UNSET)

        safety_reasons = cast(list[str], d.pop("safety_reasons", UNSET))

        embedding_provider = d.pop("embedding_provider", UNSET)

        embedding_model = d.pop("embedding_model", UNSET)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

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

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        embedding_dimensions = d.pop("embedding_dimensions", UNSET)

        revision_series_id = d.pop("revision_series_id", UNSET)

        revision = d.pop("revision", UNSET)

        previous_memory_id = d.pop("previous_memory_id", UNSET)

        revision_reason = d.pop("revision_reason", UNSET)

        _superseded_at = d.pop("superseded_at", UNSET)
        superseded_at: datetime.datetime | Unset
        if isinstance(_superseded_at, Unset):
            superseded_at = UNSET
        else:
            superseded_at = isoparse(_superseded_at)

        memory = cls(
            id=id,
            tenant_id=tenant_id,
            scope=scope,
            agent_id=agent_id,
            workspace_id=workspace_id,
            task_id=task_id,
            kind=kind,
            content=content,
            metadata=metadata,
            provenance=provenance,
            consent_basis=consent_basis,
            safety_status=safety_status,
            safety_reasons=safety_reasons,
            embedding_provider=embedding_provider,
            embedding_model=embedding_model,
            retention_until=retention_until,
            created_at=created_at,
            updated_at=updated_at,
            policy_scope_id=policy_scope_id,
            content_digest=content_digest,
            embedding_dimensions=embedding_dimensions,
            revision_series_id=revision_series_id,
            revision=revision,
            previous_memory_id=previous_memory_id,
            revision_reason=revision_reason,
            superseded_at=superseded_at,
        )

        memory.additional_properties = d
        return memory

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
