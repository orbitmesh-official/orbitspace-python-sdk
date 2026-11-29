from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_memory_request_metadata import CreateMemoryRequestMetadata
    from ..models.memory_execution import MemoryExecution
    from ..models.memory_provenance import MemoryProvenance


T = TypeVar("T", bound="CreateMemoryRequest")


@_attrs_define
class CreateMemoryRequest:
    """
    Attributes:
        memory_id (str | Unset):
        scope (str | Unset):
        agent_id (str | Unset):
        workspace_id (str | Unset):
        task_id (str | Unset):
        kind (str | Unset):
        content (str | Unset):
        metadata (CreateMemoryRequestMetadata | Unset):
        provenance (MemoryProvenance | Unset):
        consent_basis (str | Unset):
        retention_until (datetime.datetime | Unset):
        idempotency_key (str | Unset):
        policy_scope_id (str | Unset):
        execution (MemoryExecution | Unset): Worker calls require a currently leased Run owned by the credential
            identity.
             This context is transport data, never model-chosen tool arguments.
    """

    memory_id: str | Unset = UNSET
    scope: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    content: str | Unset = UNSET
    metadata: CreateMemoryRequestMetadata | Unset = UNSET
    provenance: MemoryProvenance | Unset = UNSET
    consent_basis: str | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    execution: MemoryExecution | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        memory_id = self.memory_id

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

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        idempotency_key = self.idempotency_key

        policy_scope_id = self.policy_scope_id

        execution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution, Unset):
            execution = self.execution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if memory_id is not UNSET:
            field_dict["memory_id"] = memory_id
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
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if execution is not UNSET:
            field_dict["execution"] = execution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_memory_request_metadata import CreateMemoryRequestMetadata
        from ..models.memory_execution import MemoryExecution
        from ..models.memory_provenance import MemoryProvenance

        d = dict(src_dict)
        memory_id = d.pop("memory_id", UNSET)

        scope = d.pop("scope", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        kind = d.pop("kind", UNSET)

        content = d.pop("content", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateMemoryRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateMemoryRequestMetadata.from_dict(_metadata)

        _provenance = d.pop("provenance", UNSET)
        provenance: MemoryProvenance | Unset
        if isinstance(_provenance, Unset):
            provenance = UNSET
        else:
            provenance = MemoryProvenance.from_dict(_provenance)

        consent_basis = d.pop("consent_basis", UNSET)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

        idempotency_key = d.pop("idempotency_key", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        _execution = d.pop("execution", UNSET)
        execution: MemoryExecution | Unset
        if isinstance(_execution, Unset):
            execution = UNSET
        else:
            execution = MemoryExecution.from_dict(_execution)

        create_memory_request = cls(
            memory_id=memory_id,
            scope=scope,
            agent_id=agent_id,
            workspace_id=workspace_id,
            task_id=task_id,
            kind=kind,
            content=content,
            metadata=metadata,
            provenance=provenance,
            consent_basis=consent_basis,
            retention_until=retention_until,
            idempotency_key=idempotency_key,
            policy_scope_id=policy_scope_id,
            execution=execution,
        )

        create_memory_request.additional_properties = d
        return create_memory_request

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
