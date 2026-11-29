from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.a2a_agent_skill import A2AAgentSkill


T = TypeVar("T", bound="A2AAgentPublication")


@_attrs_define
class A2AAgentPublication:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        agent_version_id (str | Unset):
        environment_version_id (str | Unset):
        name (str | Unset):
        description (str | Unset):
        card_version (str | Unset):
        documentation_url (str | Unset):
        icon_url (str | Unset):
        default_input_modes (list[str] | Unset):
        default_output_modes (list[str] | Unset):
        skills (list[A2AAgentSkill] | Unset):
        enabled (bool | Unset):
        state_version (str | Unset):
        content_digest (str | Unset):
        agent_card_path (str | Unset):
        interface_path (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        policy_scope_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    card_version: str | Unset = UNSET
    documentation_url: str | Unset = UNSET
    icon_url: str | Unset = UNSET
    default_input_modes: list[str] | Unset = UNSET
    default_output_modes: list[str] | Unset = UNSET
    skills: list[A2AAgentSkill] | Unset = UNSET
    enabled: bool | Unset = UNSET
    state_version: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    agent_card_path: str | Unset = UNSET
    interface_path: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        agent_version_id = self.agent_version_id

        environment_version_id = self.environment_version_id

        name = self.name

        description = self.description

        card_version = self.card_version

        documentation_url = self.documentation_url

        icon_url = self.icon_url

        default_input_modes: list[str] | Unset = UNSET
        if not isinstance(self.default_input_modes, Unset):
            default_input_modes = self.default_input_modes

        default_output_modes: list[str] | Unset = UNSET
        if not isinstance(self.default_output_modes, Unset):
            default_output_modes = self.default_output_modes

        skills: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skills, Unset):
            skills = []
            for skills_item_data in self.skills:
                skills_item = skills_item_data.to_dict()
                skills.append(skills_item)

        enabled = self.enabled

        state_version = self.state_version

        content_digest = self.content_digest

        agent_card_path = self.agent_card_path

        interface_path = self.interface_path

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if card_version is not UNSET:
            field_dict["card_version"] = card_version
        if documentation_url is not UNSET:
            field_dict["documentation_url"] = documentation_url
        if icon_url is not UNSET:
            field_dict["icon_url"] = icon_url
        if default_input_modes is not UNSET:
            field_dict["default_input_modes"] = default_input_modes
        if default_output_modes is not UNSET:
            field_dict["default_output_modes"] = default_output_modes
        if skills is not UNSET:
            field_dict["skills"] = skills
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if agent_card_path is not UNSET:
            field_dict["agent_card_path"] = agent_card_path
        if interface_path is not UNSET:
            field_dict["interface_path"] = interface_path
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.a2a_agent_skill import A2AAgentSkill

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        card_version = d.pop("card_version", UNSET)

        documentation_url = d.pop("documentation_url", UNSET)

        icon_url = d.pop("icon_url", UNSET)

        default_input_modes = cast(list[str], d.pop("default_input_modes", UNSET))

        default_output_modes = cast(list[str], d.pop("default_output_modes", UNSET))

        _skills = d.pop("skills", UNSET)
        skills: list[A2AAgentSkill] | Unset = UNSET
        if _skills is not UNSET:
            skills = []
            for skills_item_data in _skills:
                skills_item = A2AAgentSkill.from_dict(skills_item_data)

                skills.append(skills_item)

        enabled = d.pop("enabled", UNSET)

        state_version = d.pop("state_version", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        agent_card_path = d.pop("agent_card_path", UNSET)

        interface_path = d.pop("interface_path", UNSET)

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

        a2a_agent_publication = cls(
            id=id,
            tenant_id=tenant_id,
            agent_version_id=agent_version_id,
            environment_version_id=environment_version_id,
            name=name,
            description=description,
            card_version=card_version,
            documentation_url=documentation_url,
            icon_url=icon_url,
            default_input_modes=default_input_modes,
            default_output_modes=default_output_modes,
            skills=skills,
            enabled=enabled,
            state_version=state_version,
            content_digest=content_digest,
            agent_card_path=agent_card_path,
            interface_path=interface_path,
            created_at=created_at,
            updated_at=updated_at,
            policy_scope_id=policy_scope_id,
        )

        a2a_agent_publication.additional_properties = d
        return a2a_agent_publication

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
