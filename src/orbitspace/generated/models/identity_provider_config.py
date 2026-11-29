from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IdentityProviderConfig")


@_attrs_define
class IdentityProviderConfig:
    """
    Attributes:
        display_name (str | Unset):
        issuer_uri (str | Unset):
        audience (str | Unset):
        tenant_claim (str | Unset):
        groups_claim (str | Unset):
        email_claim (str | Unset):
        display_name_claim (str | Unset):
        jit_enabled (bool | Unset):
        default_role (str | Unset):
        saml_entity_id (str | Unset):
        saml_metadata_url (str | Unset):
        saml_sp_entity_id (str | Unset):
        saml_acs_url (str | Unset):
    """

    display_name: str | Unset = UNSET
    issuer_uri: str | Unset = UNSET
    audience: str | Unset = UNSET
    tenant_claim: str | Unset = UNSET
    groups_claim: str | Unset = UNSET
    email_claim: str | Unset = UNSET
    display_name_claim: str | Unset = UNSET
    jit_enabled: bool | Unset = UNSET
    default_role: str | Unset = UNSET
    saml_entity_id: str | Unset = UNSET
    saml_metadata_url: str | Unset = UNSET
    saml_sp_entity_id: str | Unset = UNSET
    saml_acs_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        issuer_uri = self.issuer_uri

        audience = self.audience

        tenant_claim = self.tenant_claim

        groups_claim = self.groups_claim

        email_claim = self.email_claim

        display_name_claim = self.display_name_claim

        jit_enabled = self.jit_enabled

        default_role = self.default_role

        saml_entity_id = self.saml_entity_id

        saml_metadata_url = self.saml_metadata_url

        saml_sp_entity_id = self.saml_sp_entity_id

        saml_acs_url = self.saml_acs_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if issuer_uri is not UNSET:
            field_dict["issuer_uri"] = issuer_uri
        if audience is not UNSET:
            field_dict["audience"] = audience
        if tenant_claim is not UNSET:
            field_dict["tenant_claim"] = tenant_claim
        if groups_claim is not UNSET:
            field_dict["groups_claim"] = groups_claim
        if email_claim is not UNSET:
            field_dict["email_claim"] = email_claim
        if display_name_claim is not UNSET:
            field_dict["display_name_claim"] = display_name_claim
        if jit_enabled is not UNSET:
            field_dict["jit_enabled"] = jit_enabled
        if default_role is not UNSET:
            field_dict["default_role"] = default_role
        if saml_entity_id is not UNSET:
            field_dict["saml_entity_id"] = saml_entity_id
        if saml_metadata_url is not UNSET:
            field_dict["saml_metadata_url"] = saml_metadata_url
        if saml_sp_entity_id is not UNSET:
            field_dict["saml_sp_entity_id"] = saml_sp_entity_id
        if saml_acs_url is not UNSET:
            field_dict["saml_acs_url"] = saml_acs_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("display_name", UNSET)

        issuer_uri = d.pop("issuer_uri", UNSET)

        audience = d.pop("audience", UNSET)

        tenant_claim = d.pop("tenant_claim", UNSET)

        groups_claim = d.pop("groups_claim", UNSET)

        email_claim = d.pop("email_claim", UNSET)

        display_name_claim = d.pop("display_name_claim", UNSET)

        jit_enabled = d.pop("jit_enabled", UNSET)

        default_role = d.pop("default_role", UNSET)

        saml_entity_id = d.pop("saml_entity_id", UNSET)

        saml_metadata_url = d.pop("saml_metadata_url", UNSET)

        saml_sp_entity_id = d.pop("saml_sp_entity_id", UNSET)

        saml_acs_url = d.pop("saml_acs_url", UNSET)

        identity_provider_config = cls(
            display_name=display_name,
            issuer_uri=issuer_uri,
            audience=audience,
            tenant_claim=tenant_claim,
            groups_claim=groups_claim,
            email_claim=email_claim,
            display_name_claim=display_name_claim,
            jit_enabled=jit_enabled,
            default_role=default_role,
            saml_entity_id=saml_entity_id,
            saml_metadata_url=saml_metadata_url,
            saml_sp_entity_id=saml_sp_entity_id,
            saml_acs_url=saml_acs_url,
        )

        identity_provider_config.additional_properties = d
        return identity_provider_config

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
