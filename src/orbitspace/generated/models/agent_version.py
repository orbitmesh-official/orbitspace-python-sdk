from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_profile import ModelProfile


T = TypeVar("T", bound="AgentVersion")


@_attrs_define
class AgentVersion:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        agent_id (str | Unset):
        version (int | Unset):
        instructions (str | Unset):
        model_profile (ModelProfile | Unset): ModelProfile is immutable execution routing metadata plus the effective
            model
             invocation configuration. It never contains a credential value; every
             secret_ref is resolved by the Agent Runtime immediately before the AgentEngine
             invocation starts.
        created_at (datetime.datetime | Unset):
        content_digest (str | Unset):
        model_policy_ref (str | Unset):
        policy_scope_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    version: int | Unset = UNSET
    instructions: str | Unset = UNSET
    model_profile: ModelProfile | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    content_digest: str | Unset = UNSET
    model_policy_ref: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        agent_id = self.agent_id

        version = self.version

        instructions = self.instructions

        model_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_profile, Unset):
            model_profile = self.model_profile.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        content_digest = self.content_digest

        model_policy_ref = self.model_policy_ref

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if version is not UNSET:
            field_dict["version"] = version
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if model_profile is not UNSET:
            field_dict["model_profile"] = model_profile
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if model_policy_ref is not UNSET:
            field_dict["model_policy_ref"] = model_policy_ref
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_profile import ModelProfile

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        version = d.pop("version", UNSET)

        instructions = d.pop("instructions", UNSET)

        _model_profile = d.pop("model_profile", UNSET)
        model_profile: ModelProfile | Unset
        if isinstance(_model_profile, Unset):
            model_profile = UNSET
        else:
            model_profile = ModelProfile.from_dict(_model_profile)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        content_digest = d.pop("content_digest", UNSET)

        model_policy_ref = d.pop("model_policy_ref", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        agent_version = cls(
            id=id,
            tenant_id=tenant_id,
            agent_id=agent_id,
            version=version,
            instructions=instructions,
            model_profile=model_profile,
            created_at=created_at,
            content_digest=content_digest,
            model_policy_ref=model_policy_ref,
            policy_scope_id=policy_scope_id,
        )

        agent_version.additional_properties = d
        return agent_version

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
