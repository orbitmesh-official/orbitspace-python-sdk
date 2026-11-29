from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_semantic_extraction_policy import (
        MemorySemanticExtractionPolicy,
    )


T = TypeVar("T", bound="SetMemoryRuntimePolicyRequest")


@_attrs_define
class SetMemoryRuntimePolicyRequest:
    """
    Attributes:
        scope (str | Unset):
        resource_id (str | Unset):
        use_scopes (list[str] | Unset):
        contribute_scopes (list[str] | Unset):
        expected_state_version (str | Unset):
        completion_extraction_enabled (bool | Unset):
        semantic_extraction (MemorySemanticExtractionPolicy | Unset): Tenant-only opt-in. Omitted means no background
            model spend.
    """

    scope: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    use_scopes: list[str] | Unset = UNSET
    contribute_scopes: list[str] | Unset = UNSET
    expected_state_version: str | Unset = UNSET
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

        expected_state_version = self.expected_state_version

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
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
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

        expected_state_version = d.pop("expected_state_version", UNSET)

        completion_extraction_enabled = d.pop("completion_extraction_enabled", UNSET)

        _semantic_extraction = d.pop("semantic_extraction", UNSET)
        semantic_extraction: MemorySemanticExtractionPolicy | Unset
        if isinstance(_semantic_extraction, Unset):
            semantic_extraction = UNSET
        else:
            semantic_extraction = MemorySemanticExtractionPolicy.from_dict(
                _semantic_extraction
            )

        set_memory_runtime_policy_request = cls(
            scope=scope,
            resource_id=resource_id,
            use_scopes=use_scopes,
            contribute_scopes=contribute_scopes,
            expected_state_version=expected_state_version,
            completion_extraction_enabled=completion_extraction_enabled,
            semantic_extraction=semantic_extraction,
        )

        set_memory_runtime_policy_request.additional_properties = d
        return set_memory_runtime_policy_request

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
