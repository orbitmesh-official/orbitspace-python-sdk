from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResolveModelPolicyRequest")


@_attrs_define
class ResolveModelPolicyRequest:
    """
    Attributes:
        reference (str | Unset):
        excluded_provider_registry_version_ids (list[str] | Unset):
        policy_scope_id (str | Unset):
    """

    reference: str | Unset = UNSET
    excluded_provider_registry_version_ids: list[str] | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        excluded_provider_registry_version_ids: list[str] | Unset = UNSET
        if not isinstance(self.excluded_provider_registry_version_ids, Unset):
            excluded_provider_registry_version_ids = (
                self.excluded_provider_registry_version_ids
            )

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reference is not UNSET:
            field_dict["reference"] = reference
        if excluded_provider_registry_version_ids is not UNSET:
            field_dict["excluded_provider_registry_version_ids"] = (
                excluded_provider_registry_version_ids
            )
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reference = d.pop("reference", UNSET)

        excluded_provider_registry_version_ids = cast(
            list[str], d.pop("excluded_provider_registry_version_ids", UNSET)
        )

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        resolve_model_policy_request = cls(
            reference=reference,
            excluded_provider_registry_version_ids=excluded_provider_registry_version_ids,
            policy_scope_id=policy_scope_id,
        )

        resolve_model_policy_request.additional_properties = d
        return resolve_model_policy_request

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
