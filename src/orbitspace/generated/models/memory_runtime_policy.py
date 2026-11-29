from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_semantic_extraction_policy import (
        MemorySemanticExtractionPolicy,
    )


T = TypeVar("T", bound="MemoryRuntimePolicy")


@_attrs_define
class MemoryRuntimePolicy:
    """
    Attributes:
        scope (str | Unset):
        resource_id (str | Unset):
        use_scopes (list[str] | Unset):
        contribute_scopes (list[str] | Unset):
        state_version (str | Unset):
        updated_by (str | Unset):
        updated_at (datetime.datetime | Unset):
        completion_extraction_enabled (bool | Unset): Tenant default is false; existing persisted overrides also fail
            closed.
             Completion extraction requires every effective policy to enable it.
        semantic_extraction (MemorySemanticExtractionPolicy | Unset): Tenant-only opt-in. Omitted means no background
            model spend.
    """

    scope: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    use_scopes: list[str] | Unset = UNSET
    contribute_scopes: list[str] | Unset = UNSET
    state_version: str | Unset = UNSET
    updated_by: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    completion_extraction_enabled: bool | Unset = UNSET
    semantic_extraction: MemorySemanticExtractionPolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        resource_id = self.resource_id

        use_scopes: list[str] | Unset = UNSET
        if not isinstance(self.use_scopes, Unset):
            use_scopes = self.use_scopes

        contribute_scopes: list[str] | Unset = UNSET
        if not isinstance(self.contribute_scopes, Unset):
            contribute_scopes = self.contribute_scopes

        state_version = self.state_version

        updated_by = self.updated_by

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        completion_extraction_enabled = self.completion_extraction_enabled

        semantic_extraction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.semantic_extraction, Unset):
            semantic_extraction = self.semantic_extraction.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope is not UNSET:
            field_dict["scope"] = scope
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if use_scopes is not UNSET:
            field_dict["use_scopes"] = use_scopes
        if contribute_scopes is not UNSET:
            field_dict["contribute_scopes"] = contribute_scopes
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if updated_by is not UNSET:
            field_dict["updated_by"] = updated_by
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if completion_extraction_enabled is not UNSET:
            field_dict["completion_extraction_enabled"] = completion_extraction_enabled
        if semantic_extraction is not UNSET:
            field_dict["semantic_extraction"] = semantic_extraction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_semantic_extraction_policy import (
            MemorySemanticExtractionPolicy,
        )

        d = dict(src_dict)
        scope = d.pop("scope", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        use_scopes = cast(list[str], d.pop("use_scopes", UNSET))

        contribute_scopes = cast(list[str], d.pop("contribute_scopes", UNSET))

        state_version = d.pop("state_version", UNSET)

        updated_by = d.pop("updated_by", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        completion_extraction_enabled = d.pop("completion_extraction_enabled", UNSET)

        _semantic_extraction = d.pop("semantic_extraction", UNSET)
        semantic_extraction: MemorySemanticExtractionPolicy | Unset
        if isinstance(_semantic_extraction, Unset):
            semantic_extraction = UNSET
        else:
            semantic_extraction = MemorySemanticExtractionPolicy.from_dict(
                _semantic_extraction
            )

        memory_runtime_policy = cls(
            scope=scope,
            resource_id=resource_id,
            use_scopes=use_scopes,
            contribute_scopes=contribute_scopes,
            state_version=state_version,
            updated_by=updated_by,
            updated_at=updated_at,
            completion_extraction_enabled=completion_extraction_enabled,
            semantic_extraction=semantic_extraction,
        )

        memory_runtime_policy.additional_properties = d
        return memory_runtime_policy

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
