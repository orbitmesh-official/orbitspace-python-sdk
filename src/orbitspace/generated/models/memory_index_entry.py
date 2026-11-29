from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_provenance import MemoryProvenance


T = TypeVar("T", bound="MemoryIndexEntry")


@_attrs_define
class MemoryIndexEntry:
    """An immutable reference and bounded preview. Exact content must be fetched
    again with current authorization, retention and quarantine checks.

       Attributes:
           id (str | Unset):
           content_digest (str | Unset):
           preview (str | Unset):
           content_bytes (str | Unset):
           scope (str | Unset):
           agent_id (str | Unset):
           workspace_id (str | Unset):
           task_id (str | Unset):
           kind (str | Unset):
           provenance (MemoryProvenance | Unset):
           retention_until (datetime.datetime | Unset):
           embedding_provider (str | Unset):
           embedding_model (str | Unset):
           embedding_dimensions (int | Unset):
           score (float | Unset):
           index_generation_id (str | Unset):
           match_offset_bytes (str | Unset):
           match_end_bytes (str | Unset):
           revision_series_id (str | Unset):
           revision (str | Unset):
    """

    id: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    preview: str | Unset = UNSET
    content_bytes: str | Unset = UNSET
    scope: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    provenance: MemoryProvenance | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET
    embedding_provider: str | Unset = UNSET
    embedding_model: str | Unset = UNSET
    embedding_dimensions: int | Unset = UNSET
    score: float | Unset = UNSET
    index_generation_id: str | Unset = UNSET
    match_offset_bytes: str | Unset = UNSET
    match_end_bytes: str | Unset = UNSET
    revision_series_id: str | Unset = UNSET
    revision: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        content_digest = self.content_digest

        preview = self.preview

        content_bytes = self.content_bytes

        scope = self.scope

        agent_id = self.agent_id

        workspace_id = self.workspace_id

        task_id = self.task_id

        kind = self.kind

        provenance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provenance, Unset):
            provenance = self.provenance.to_dict()

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        embedding_provider = self.embedding_provider

        embedding_model = self.embedding_model

        embedding_dimensions = self.embedding_dimensions

        score = self.score

        index_generation_id = self.index_generation_id

        match_offset_bytes = self.match_offset_bytes

        match_end_bytes = self.match_end_bytes

        revision_series_id = self.revision_series_id

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if preview is not UNSET:
            field_dict["preview"] = preview
        if content_bytes is not UNSET:
            field_dict["content_bytes"] = content_bytes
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
        if provenance is not UNSET:
            field_dict["provenance"] = provenance
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until
        if embedding_provider is not UNSET:
            field_dict["embedding_provider"] = embedding_provider
        if embedding_model is not UNSET:
            field_dict["embedding_model"] = embedding_model
        if embedding_dimensions is not UNSET:
            field_dict["embedding_dimensions"] = embedding_dimensions
        if score is not UNSET:
            field_dict["score"] = score
        if index_generation_id is not UNSET:
            field_dict["index_generation_id"] = index_generation_id
        if match_offset_bytes is not UNSET:
            field_dict["match_offset_bytes"] = match_offset_bytes
        if match_end_bytes is not UNSET:
            field_dict["match_end_bytes"] = match_end_bytes
        if revision_series_id is not UNSET:
            field_dict["revision_series_id"] = revision_series_id
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_provenance import MemoryProvenance

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        preview = d.pop("preview", UNSET)

        content_bytes = d.pop("content_bytes", UNSET)

        scope = d.pop("scope", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        kind = d.pop("kind", UNSET)

        _provenance = d.pop("provenance", UNSET)
        provenance: MemoryProvenance | Unset
        if isinstance(_provenance, Unset):
            provenance = UNSET
        else:
            provenance = MemoryProvenance.from_dict(_provenance)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

        embedding_provider = d.pop("embedding_provider", UNSET)

        embedding_model = d.pop("embedding_model", UNSET)

        embedding_dimensions = d.pop("embedding_dimensions", UNSET)

        score = d.pop("score", UNSET)

        index_generation_id = d.pop("index_generation_id", UNSET)

        match_offset_bytes = d.pop("match_offset_bytes", UNSET)

        match_end_bytes = d.pop("match_end_bytes", UNSET)

        revision_series_id = d.pop("revision_series_id", UNSET)

        revision = d.pop("revision", UNSET)

        memory_index_entry = cls(
            id=id,
            content_digest=content_digest,
            preview=preview,
            content_bytes=content_bytes,
            scope=scope,
            agent_id=agent_id,
            workspace_id=workspace_id,
            task_id=task_id,
            kind=kind,
            provenance=provenance,
            retention_until=retention_until,
            embedding_provider=embedding_provider,
            embedding_model=embedding_model,
            embedding_dimensions=embedding_dimensions,
            score=score,
            index_generation_id=index_generation_id,
            match_offset_bytes=match_offset_bytes,
            match_end_bytes=match_end_bytes,
            revision_series_id=revision_series_id,
            revision=revision,
        )

        memory_index_entry.additional_properties = d
        return memory_index_entry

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
