from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSourceRepositoryGrantRequest")


@_attrs_define
class CreateSourceRepositoryGrantRequest:
    """
    Attributes:
        repository_id (str | Unset):
        policy_scope_id (str | Unset):
        access_mode (str | Unset):
        allowed_ref_patterns (list[str] | Unset):
        denied_ref_patterns (list[str] | Unset):
        allow_submodules (bool | Unset):
        allow_lfs (bool | Unset):
        publication_policy_ref (str | Unset):
    """

    repository_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    access_mode: str | Unset = UNSET
    allowed_ref_patterns: list[str] | Unset = UNSET
    denied_ref_patterns: list[str] | Unset = UNSET
    allow_submodules: bool | Unset = UNSET
    allow_lfs: bool | Unset = UNSET
    publication_policy_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository_id = self.repository_id

        policy_scope_id = self.policy_scope_id

        access_mode = self.access_mode

        allowed_ref_patterns: list[str] | Unset = UNSET
        if not isinstance(self.allowed_ref_patterns, Unset):
            allowed_ref_patterns = self.allowed_ref_patterns

        denied_ref_patterns: list[str] | Unset = UNSET
        if not isinstance(self.denied_ref_patterns, Unset):
            denied_ref_patterns = self.denied_ref_patterns

        allow_submodules = self.allow_submodules

        allow_lfs = self.allow_lfs

        publication_policy_ref = self.publication_policy_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if access_mode is not UNSET:
            field_dict["access_mode"] = access_mode
        if allowed_ref_patterns is not UNSET:
            field_dict["allowed_ref_patterns"] = allowed_ref_patterns
        if denied_ref_patterns is not UNSET:
            field_dict["denied_ref_patterns"] = denied_ref_patterns
        if allow_submodules is not UNSET:
            field_dict["allow_submodules"] = allow_submodules
        if allow_lfs is not UNSET:
            field_dict["allow_lfs"] = allow_lfs
        if publication_policy_ref is not UNSET:
            field_dict["publication_policy_ref"] = publication_policy_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository_id = d.pop("repository_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        access_mode = d.pop("access_mode", UNSET)

        allowed_ref_patterns = cast(list[str], d.pop("allowed_ref_patterns", UNSET))

        denied_ref_patterns = cast(list[str], d.pop("denied_ref_patterns", UNSET))

        allow_submodules = d.pop("allow_submodules", UNSET)

        allow_lfs = d.pop("allow_lfs", UNSET)

        publication_policy_ref = d.pop("publication_policy_ref", UNSET)

        create_source_repository_grant_request = cls(
            repository_id=repository_id,
            policy_scope_id=policy_scope_id,
            access_mode=access_mode,
            allowed_ref_patterns=allowed_ref_patterns,
            denied_ref_patterns=denied_ref_patterns,
            allow_submodules=allow_submodules,
            allow_lfs=allow_lfs,
            publication_policy_ref=publication_policy_ref,
        )

        create_source_repository_grant_request.additional_properties = d
        return create_source_repository_grant_request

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
