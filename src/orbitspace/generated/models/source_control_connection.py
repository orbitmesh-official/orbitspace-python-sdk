from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_control_connection_config import SourceControlConnectionConfig


T = TypeVar("T", bound="SourceControlConnection")


@_attrs_define
class SourceControlConnection:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        name (str | Unset):
        provider (str | Unset):
        auth_mode (str | Unset):
        status (str | Unset):
        config (SourceControlConnectionConfig | Unset):
        last_verified_at (datetime.datetime | Unset):
        last_error (str | Unset):
        created_by (str | Unset):
        revoked_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        credential_configured (bool | Unset):
        credential_kind (str | Unset):
        credential_expires_at (datetime.datetime | Unset):
        credential_generation (str | Unset):
        provider_api_credential_configured (bool | Unset): Provider API credentials are used by the Control Plane for
            pull requests,
             checks and releases. Git transport credentials remain operation-scoped to
             Runtime workloads and never cross this boundary.
        provider_api_credential_kind (str | Unset):
        provider_api_credential_generation (str | Unset):
        provider_api_credential_reuses_transport (bool | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    name: str | Unset = UNSET
    provider: str | Unset = UNSET
    auth_mode: str | Unset = UNSET
    status: str | Unset = UNSET
    config: SourceControlConnectionConfig | Unset = UNSET
    last_verified_at: datetime.datetime | Unset = UNSET
    last_error: str | Unset = UNSET
    created_by: str | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    credential_configured: bool | Unset = UNSET
    credential_kind: str | Unset = UNSET
    credential_expires_at: datetime.datetime | Unset = UNSET
    credential_generation: str | Unset = UNSET
    provider_api_credential_configured: bool | Unset = UNSET
    provider_api_credential_kind: str | Unset = UNSET
    provider_api_credential_generation: str | Unset = UNSET
    provider_api_credential_reuses_transport: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        name = self.name

        provider = self.provider

        auth_mode = self.auth_mode

        status = self.status

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        last_verified_at: str | Unset = UNSET
        if not isinstance(self.last_verified_at, Unset):
            last_verified_at = self.last_verified_at.isoformat()

        last_error = self.last_error

        created_by = self.created_by

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        credential_configured = self.credential_configured

        credential_kind = self.credential_kind

        credential_expires_at: str | Unset = UNSET
        if not isinstance(self.credential_expires_at, Unset):
            credential_expires_at = self.credential_expires_at.isoformat()

        credential_generation = self.credential_generation

        provider_api_credential_configured = self.provider_api_credential_configured

        provider_api_credential_kind = self.provider_api_credential_kind

        provider_api_credential_generation = self.provider_api_credential_generation

        provider_api_credential_reuses_transport = (
            self.provider_api_credential_reuses_transport
        )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if name is not UNSET:
            field_dict["name"] = name
        if provider is not UNSET:
            field_dict["provider"] = provider
        if auth_mode is not UNSET:
            field_dict["auth_mode"] = auth_mode
        if status is not UNSET:
            field_dict["status"] = status
        if config is not UNSET:
            field_dict["config"] = config
        if last_verified_at is not UNSET:
            field_dict["last_verified_at"] = last_verified_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if credential_configured is not UNSET:
            field_dict["credential_configured"] = credential_configured
        if credential_kind is not UNSET:
            field_dict["credential_kind"] = credential_kind
        if credential_expires_at is not UNSET:
            field_dict["credential_expires_at"] = credential_expires_at
        if credential_generation is not UNSET:
            field_dict["credential_generation"] = credential_generation
        if provider_api_credential_configured is not UNSET:
            field_dict["provider_api_credential_configured"] = (
                provider_api_credential_configured
            )
        if provider_api_credential_kind is not UNSET:
            field_dict["provider_api_credential_kind"] = provider_api_credential_kind
        if provider_api_credential_generation is not UNSET:
            field_dict["provider_api_credential_generation"] = (
                provider_api_credential_generation
            )
        if provider_api_credential_reuses_transport is not UNSET:
            field_dict["provider_api_credential_reuses_transport"] = (
                provider_api_credential_reuses_transport
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_control_connection_config import (
            SourceControlConnectionConfig,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        name = d.pop("name", UNSET)

        provider = d.pop("provider", UNSET)

        auth_mode = d.pop("auth_mode", UNSET)

        status = d.pop("status", UNSET)

        _config = d.pop("config", UNSET)
        config: SourceControlConnectionConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = SourceControlConnectionConfig.from_dict(_config)

        _last_verified_at = d.pop("last_verified_at", UNSET)
        last_verified_at: datetime.datetime | Unset
        if isinstance(_last_verified_at, Unset):
            last_verified_at = UNSET
        else:
            last_verified_at = isoparse(_last_verified_at)

        last_error = d.pop("last_error", UNSET)

        created_by = d.pop("created_by", UNSET)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = isoparse(_revoked_at)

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

        credential_configured = d.pop("credential_configured", UNSET)

        credential_kind = d.pop("credential_kind", UNSET)

        _credential_expires_at = d.pop("credential_expires_at", UNSET)
        credential_expires_at: datetime.datetime | Unset
        if isinstance(_credential_expires_at, Unset):
            credential_expires_at = UNSET
        else:
            credential_expires_at = isoparse(_credential_expires_at)

        credential_generation = d.pop("credential_generation", UNSET)

        provider_api_credential_configured = d.pop(
            "provider_api_credential_configured", UNSET
        )

        provider_api_credential_kind = d.pop("provider_api_credential_kind", UNSET)

        provider_api_credential_generation = d.pop(
            "provider_api_credential_generation", UNSET
        )

        provider_api_credential_reuses_transport = d.pop(
            "provider_api_credential_reuses_transport", UNSET
        )

        source_control_connection = cls(
            id=id,
            tenant_id=tenant_id,
            name=name,
            provider=provider,
            auth_mode=auth_mode,
            status=status,
            config=config,
            last_verified_at=last_verified_at,
            last_error=last_error,
            created_by=created_by,
            revoked_at=revoked_at,
            created_at=created_at,
            updated_at=updated_at,
            credential_configured=credential_configured,
            credential_kind=credential_kind,
            credential_expires_at=credential_expires_at,
            credential_generation=credential_generation,
            provider_api_credential_configured=provider_api_credential_configured,
            provider_api_credential_kind=provider_api_credential_kind,
            provider_api_credential_generation=provider_api_credential_generation,
            provider_api_credential_reuses_transport=provider_api_credential_reuses_transport,
        )

        source_control_connection.additional_properties = d
        return source_control_connection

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
