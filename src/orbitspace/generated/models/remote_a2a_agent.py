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


T = TypeVar("T", bound="RemoteA2AAgent")


@_attrs_define
class RemoteA2AAgent:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        card_url (str | Unset):
        name (str | Unset):
        description (str | Unset):
        version (str | Unset):
        documentation_url (str | Unset):
        icon_url (str | Unset):
        interface_url (str | Unset):
        interface_tenant (str | Unset):
        protocol_binding (str | Unset):
        protocol_version (str | Unset):
        default_input_modes (list[str] | Unset):
        default_output_modes (list[str] | Unset):
        skills (list[A2AAgentSkill] | Unset):
        credential_reference (str | Unset):
        require_signed_card (bool | Unset):
        signature_status (str | Unset):
        signature_key_id (str | Unset):
        card_digest (str | Unset):
        enabled (bool | Unset):
        state_version (str | Unset):
        card_fetched_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    card_url: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    version: str | Unset = UNSET
    documentation_url: str | Unset = UNSET
    icon_url: str | Unset = UNSET
    interface_url: str | Unset = UNSET
    interface_tenant: str | Unset = UNSET
    protocol_binding: str | Unset = UNSET
    protocol_version: str | Unset = UNSET
    default_input_modes: list[str] | Unset = UNSET
    default_output_modes: list[str] | Unset = UNSET
    skills: list[A2AAgentSkill] | Unset = UNSET
    credential_reference: str | Unset = UNSET
    require_signed_card: bool | Unset = UNSET
    signature_status: str | Unset = UNSET
    signature_key_id: str | Unset = UNSET
    card_digest: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    state_version: str | Unset = UNSET
    card_fetched_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        card_url = self.card_url

        name = self.name

        description = self.description

        version = self.version

        documentation_url = self.documentation_url

        icon_url = self.icon_url

        interface_url = self.interface_url

        interface_tenant = self.interface_tenant

        protocol_binding = self.protocol_binding

        protocol_version = self.protocol_version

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

        credential_reference = self.credential_reference

        require_signed_card = self.require_signed_card

        signature_status = self.signature_status

        signature_key_id = self.signature_key_id

        card_digest = self.card_digest

        enabled = self.enabled

        state_version = self.state_version

        card_fetched_at: str | Unset = UNSET
        if not isinstance(self.card_fetched_at, Unset):
            card_fetched_at = self.card_fetched_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if card_url is not UNSET:
            field_dict["card_url"] = card_url
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if version is not UNSET:
            field_dict["version"] = version
        if documentation_url is not UNSET:
            field_dict["documentation_url"] = documentation_url
        if icon_url is not UNSET:
            field_dict["icon_url"] = icon_url
        if interface_url is not UNSET:
            field_dict["interface_url"] = interface_url
        if interface_tenant is not UNSET:
            field_dict["interface_tenant"] = interface_tenant
        if protocol_binding is not UNSET:
            field_dict["protocol_binding"] = protocol_binding
        if protocol_version is not UNSET:
            field_dict["protocol_version"] = protocol_version
        if default_input_modes is not UNSET:
            field_dict["default_input_modes"] = default_input_modes
        if default_output_modes is not UNSET:
            field_dict["default_output_modes"] = default_output_modes
        if skills is not UNSET:
            field_dict["skills"] = skills
        if credential_reference is not UNSET:
            field_dict["credential_reference"] = credential_reference
        if require_signed_card is not UNSET:
            field_dict["require_signed_card"] = require_signed_card
        if signature_status is not UNSET:
            field_dict["signature_status"] = signature_status
        if signature_key_id is not UNSET:
            field_dict["signature_key_id"] = signature_key_id
        if card_digest is not UNSET:
            field_dict["card_digest"] = card_digest
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if card_fetched_at is not UNSET:
            field_dict["card_fetched_at"] = card_fetched_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.a2a_agent_skill import A2AAgentSkill

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        card_url = d.pop("card_url", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        version = d.pop("version", UNSET)

        documentation_url = d.pop("documentation_url", UNSET)

        icon_url = d.pop("icon_url", UNSET)

        interface_url = d.pop("interface_url", UNSET)

        interface_tenant = d.pop("interface_tenant", UNSET)

        protocol_binding = d.pop("protocol_binding", UNSET)

        protocol_version = d.pop("protocol_version", UNSET)

        default_input_modes = cast(list[str], d.pop("default_input_modes", UNSET))

        default_output_modes = cast(list[str], d.pop("default_output_modes", UNSET))

        _skills = d.pop("skills", UNSET)
        skills: list[A2AAgentSkill] | Unset = UNSET
        if _skills is not UNSET:
            skills = []
            for skills_item_data in _skills:
                skills_item = A2AAgentSkill.from_dict(skills_item_data)

                skills.append(skills_item)

        credential_reference = d.pop("credential_reference", UNSET)

        require_signed_card = d.pop("require_signed_card", UNSET)

        signature_status = d.pop("signature_status", UNSET)

        signature_key_id = d.pop("signature_key_id", UNSET)

        card_digest = d.pop("card_digest", UNSET)

        enabled = d.pop("enabled", UNSET)

        state_version = d.pop("state_version", UNSET)

        _card_fetched_at = d.pop("card_fetched_at", UNSET)
        card_fetched_at: datetime.datetime | Unset
        if isinstance(_card_fetched_at, Unset):
            card_fetched_at = UNSET
        else:
            card_fetched_at = isoparse(_card_fetched_at)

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

        remote_a2a_agent = cls(
            id=id,
            tenant_id=tenant_id,
            card_url=card_url,
            name=name,
            description=description,
            version=version,
            documentation_url=documentation_url,
            icon_url=icon_url,
            interface_url=interface_url,
            interface_tenant=interface_tenant,
            protocol_binding=protocol_binding,
            protocol_version=protocol_version,
            default_input_modes=default_input_modes,
            default_output_modes=default_output_modes,
            skills=skills,
            credential_reference=credential_reference,
            require_signed_card=require_signed_card,
            signature_status=signature_status,
            signature_key_id=signature_key_id,
            card_digest=card_digest,
            enabled=enabled,
            state_version=state_version,
            card_fetched_at=card_fetched_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        remote_a2a_agent.additional_properties = d
        return remote_a2a_agent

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
