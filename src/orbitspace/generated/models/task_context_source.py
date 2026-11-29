from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskContextSource")


@_attrs_define
class TaskContextSource:
    """
    Attributes:
        kind (str | Unset):
        resource_id (str | Unset):
        reference (str | Unset):
        version_id (str | Unset):
        content_digest (str | Unset):
        scope (str | Unset):
        revision (str | Unset):
        path (str | Unset):
        source_kind (str | Unset):
        source_id (str | Unset):
        source_uri (str | Unset):
        index_generation_id (str | Unset):
        first_event_sequence (str | Unset):
        last_event_sequence (str | Unset):
        access_count (str | Unset):
    """

    kind: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    reference: str | Unset = UNSET
    version_id: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    scope: str | Unset = UNSET
    revision: str | Unset = UNSET
    path: str | Unset = UNSET
    source_kind: str | Unset = UNSET
    source_id: str | Unset = UNSET
    source_uri: str | Unset = UNSET
    index_generation_id: str | Unset = UNSET
    first_event_sequence: str | Unset = UNSET
    last_event_sequence: str | Unset = UNSET
    access_count: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        resource_id = self.resource_id

        reference = self.reference

        version_id = self.version_id

        content_digest = self.content_digest

        scope = self.scope

        revision = self.revision

        path = self.path

        source_kind = self.source_kind

        source_id = self.source_id

        source_uri = self.source_uri

        index_generation_id = self.index_generation_id

        first_event_sequence = self.first_event_sequence

        last_event_sequence = self.last_event_sequence

        access_count = self.access_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if reference is not UNSET:
            field_dict["reference"] = reference
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if scope is not UNSET:
            field_dict["scope"] = scope
        if revision is not UNSET:
            field_dict["revision"] = revision
        if path is not UNSET:
            field_dict["path"] = path
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if source_uri is not UNSET:
            field_dict["source_uri"] = source_uri
        if index_generation_id is not UNSET:
            field_dict["index_generation_id"] = index_generation_id
        if first_event_sequence is not UNSET:
            field_dict["first_event_sequence"] = first_event_sequence
        if last_event_sequence is not UNSET:
            field_dict["last_event_sequence"] = last_event_sequence
        if access_count is not UNSET:
            field_dict["access_count"] = access_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        reference = d.pop("reference", UNSET)

        version_id = d.pop("version_id", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        scope = d.pop("scope", UNSET)

        revision = d.pop("revision", UNSET)

        path = d.pop("path", UNSET)

        source_kind = d.pop("source_kind", UNSET)

        source_id = d.pop("source_id", UNSET)

        source_uri = d.pop("source_uri", UNSET)

        index_generation_id = d.pop("index_generation_id", UNSET)

        first_event_sequence = d.pop("first_event_sequence", UNSET)

        last_event_sequence = d.pop("last_event_sequence", UNSET)

        access_count = d.pop("access_count", UNSET)

        task_context_source = cls(
            kind=kind,
            resource_id=resource_id,
            reference=reference,
            version_id=version_id,
            content_digest=content_digest,
            scope=scope,
            revision=revision,
            path=path,
            source_kind=source_kind,
            source_id=source_id,
            source_uri=source_uri,
            index_generation_id=index_generation_id,
            first_event_sequence=first_event_sequence,
            last_event_sequence=last_event_sequence,
            access_count=access_count,
        )

        task_context_source.additional_properties = d
        return task_context_source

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
