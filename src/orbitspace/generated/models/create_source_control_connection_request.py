from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_source_control_connection_request_config import (
        CreateSourceControlConnectionRequestConfig,
    )


T = TypeVar("T", bound="CreateSourceControlConnectionRequest")


@_attrs_define
class CreateSourceControlConnectionRequest:
    """
    Attributes:
        name (str | Unset):
        provider (str | Unset):
        auth_mode (str | Unset):
        config (CreateSourceControlConnectionRequestConfig | Unset):
        credential_binding_reference (str | Unset): A Secret Broker reference selected by an administrator. The
            reference is
             accepted on write but never returned by SourceControlConnection.
        provider_api_credential_binding_reference (str | Unset): Optional provider API token reference. Token-based Git
            connections reuse
             credential_binding_reference when this is empty. SSH connections need an
             independent value before provider API operations are available.
    """

    name: str | Unset = UNSET
    provider: str | Unset = UNSET
    auth_mode: str | Unset = UNSET
    config: CreateSourceControlConnectionRequestConfig | Unset = UNSET
    credential_binding_reference: str | Unset = UNSET
    provider_api_credential_binding_reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        provider = self.provider

        auth_mode = self.auth_mode

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        credential_binding_reference = self.credential_binding_reference

        provider_api_credential_binding_reference = (
            self.provider_api_credential_binding_reference
        )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if provider is not UNSET:
            field_dict["provider"] = provider
        if auth_mode is not UNSET:
            field_dict["auth_mode"] = auth_mode
        if config is not UNSET:
            field_dict["config"] = config
        if credential_binding_reference is not UNSET:
            field_dict["credential_binding_reference"] = credential_binding_reference
        if provider_api_credential_binding_reference is not UNSET:
            field_dict["provider_api_credential_binding_reference"] = (
                provider_api_credential_binding_reference
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_source_control_connection_request_config import (
            CreateSourceControlConnectionRequestConfig,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        provider = d.pop("provider", UNSET)

        auth_mode = d.pop("auth_mode", UNSET)

        _config = d.pop("config", UNSET)
        config: CreateSourceControlConnectionRequestConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = CreateSourceControlConnectionRequestConfig.from_dict(_config)

        credential_binding_reference = d.pop("credential_binding_reference", UNSET)

        provider_api_credential_binding_reference = d.pop(
            "provider_api_credential_binding_reference", UNSET
        )

        create_source_control_connection_request = cls(
            name=name,
            provider=provider,
            auth_mode=auth_mode,
            config=config,
            credential_binding_reference=credential_binding_reference,
            provider_api_credential_binding_reference=provider_api_credential_binding_reference,
        )

        create_source_control_connection_request.additional_properties = d
        return create_source_control_connection_request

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
