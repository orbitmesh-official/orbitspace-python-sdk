from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.a2a_agent_skill import A2AAgentSkill


T = TypeVar("T", bound="CreateA2AAgentPublicationRequest")


@_attrs_define
class CreateA2AAgentPublicationRequest:
    """
    Attributes:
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
        policy_scope_id (str | Unset):
    """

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
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.a2a_agent_skill import A2AAgentSkill

        d = dict(src_dict)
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

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        create_a2a_agent_publication_request = cls(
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
            policy_scope_id=policy_scope_id,
        )

        create_a2a_agent_publication_request.additional_properties = d
        return create_a2a_agent_publication_request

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
