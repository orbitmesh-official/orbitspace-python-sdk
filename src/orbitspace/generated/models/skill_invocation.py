from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SkillInvocation")


@_attrs_define
class SkillInvocation:
    """Server-derived immutable selection; an Agent cannot mint operator consent.

    Attributes:
        reference (str | Unset):
        registry_version_id (str | Unset):
        content_digest (str | Unset):
        actor_identity_id (str | Unset):
    """

    reference: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    actor_identity_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        registry_version_id = self.registry_version_id

        content_digest = self.content_digest

        actor_identity_id = self.actor_identity_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reference is not UNSET:
            field_dict["reference"] = reference
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if actor_identity_id is not UNSET:
            field_dict["actor_identity_id"] = actor_identity_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reference = d.pop("reference", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        actor_identity_id = d.pop("actor_identity_id", UNSET)

        skill_invocation = cls(
            reference=reference,
            registry_version_id=registry_version_id,
            content_digest=content_digest,
            actor_identity_id=actor_identity_id,
        )

        skill_invocation.additional_properties = d
        return skill_invocation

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
