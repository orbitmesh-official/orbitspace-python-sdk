from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_quota_policy import ApplicationQuotaPolicy
    from ..models.ip_access_policy import IPAccessPolicy
    from ..models.o_auth_client_jwk_set import OAuthClientJWKSet


T = TypeVar("T", bound="IntegrationClient")


@_attrs_define
class IntegrationClient:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        service_identity_id (str | Unset):
        client_id (str | Unset):
        name (str | Unset):
        description (str | Unset):
        client_type (str | Unset):
        grant_types (list[str] | Unset):
        redirect_uris (list[str] | Unset):
        allowed_origins (list[str] | Unset):
        scopes (list[str] | Unset):
        token_endpoint_auth_method (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        created_by (str | Unset):
        disabled_by (str | Unset):
        disabled_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        jwks (OAuthClientJWKSet | Unset):
        network_policy (IPAccessPolicy | Unset): Optional source restriction for machine clients; empty is unrestricted.
        quota_policy (ApplicationQuotaPolicy | Unset): UTC calendar-month limits. Zero inherits the tenant limit without
            adding
             an application limit. Every Agent Run, including delegates and retries,
             belongs to the initiating application. Cache tokens remain input tokens.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    service_identity_id: str | Unset = UNSET
    client_id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    client_type: str | Unset = UNSET
    grant_types: list[str] | Unset = UNSET
    redirect_uris: list[str] | Unset = UNSET
    allowed_origins: list[str] | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    token_endpoint_auth_method: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    created_by: str | Unset = UNSET
    disabled_by: str | Unset = UNSET
    disabled_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    jwks: OAuthClientJWKSet | Unset = UNSET
    network_policy: IPAccessPolicy | Unset = UNSET
    quota_policy: ApplicationQuotaPolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        service_identity_id = self.service_identity_id

        client_id = self.client_id

        name = self.name

        description = self.description

        client_type = self.client_type

        grant_types: list[str] | Unset = UNSET
        if not isinstance(self.grant_types, Unset):
            grant_types = self.grant_types

        redirect_uris: list[str] | Unset = UNSET
        if not isinstance(self.redirect_uris, Unset):
            redirect_uris = self.redirect_uris

        allowed_origins: list[str] | Unset = UNSET
        if not isinstance(self.allowed_origins, Unset):
            allowed_origins = self.allowed_origins

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        token_endpoint_auth_method = self.token_endpoint_auth_method

        status = self.status

        state_version = self.state_version

        created_by = self.created_by

        disabled_by = self.disabled_by

        disabled_at: str | Unset = UNSET
        if not isinstance(self.disabled_at, Unset):
            disabled_at = self.disabled_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        jwks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jwks, Unset):
            jwks = self.jwks.to_dict()

        network_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_policy, Unset):
            network_policy = self.network_policy.to_dict()

        quota_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quota_policy, Unset):
            quota_policy = self.quota_policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if service_identity_id is not UNSET:
            field_dict["service_identity_id"] = service_identity_id
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if client_type is not UNSET:
            field_dict["client_type"] = client_type
        if grant_types is not UNSET:
            field_dict["grant_types"] = grant_types
        if redirect_uris is not UNSET:
            field_dict["redirect_uris"] = redirect_uris
        if allowed_origins is not UNSET:
            field_dict["allowed_origins"] = allowed_origins
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if token_endpoint_auth_method is not UNSET:
            field_dict["token_endpoint_auth_method"] = token_endpoint_auth_method
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if disabled_by is not UNSET:
            field_dict["disabled_by"] = disabled_by
        if disabled_at is not UNSET:
            field_dict["disabled_at"] = disabled_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if jwks is not UNSET:
            field_dict["jwks"] = jwks
        if network_policy is not UNSET:
            field_dict["network_policy"] = network_policy
        if quota_policy is not UNSET:
            field_dict["quota_policy"] = quota_policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_quota_policy import ApplicationQuotaPolicy
        from ..models.ip_access_policy import IPAccessPolicy
        from ..models.o_auth_client_jwk_set import OAuthClientJWKSet

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        service_identity_id = d.pop("service_identity_id", UNSET)

        client_id = d.pop("client_id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        client_type = d.pop("client_type", UNSET)

        grant_types = cast(list[str], d.pop("grant_types", UNSET))

        redirect_uris = cast(list[str], d.pop("redirect_uris", UNSET))

        allowed_origins = cast(list[str], d.pop("allowed_origins", UNSET))

        scopes = cast(list[str], d.pop("scopes", UNSET))

        token_endpoint_auth_method = d.pop("token_endpoint_auth_method", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        created_by = d.pop("created_by", UNSET)

        disabled_by = d.pop("disabled_by", UNSET)

        _disabled_at = d.pop("disabled_at", UNSET)
        disabled_at: datetime.datetime | Unset
        if isinstance(_disabled_at, Unset):
            disabled_at = UNSET
        else:
            disabled_at = isoparse(_disabled_at)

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

        _jwks = d.pop("jwks", UNSET)
        jwks: OAuthClientJWKSet | Unset
        if isinstance(_jwks, Unset):
            jwks = UNSET
        else:
            jwks = OAuthClientJWKSet.from_dict(_jwks)

        _network_policy = d.pop("network_policy", UNSET)
        network_policy: IPAccessPolicy | Unset
        if isinstance(_network_policy, Unset):
            network_policy = UNSET
        else:
            network_policy = IPAccessPolicy.from_dict(_network_policy)

        _quota_policy = d.pop("quota_policy", UNSET)
        quota_policy: ApplicationQuotaPolicy | Unset
        if isinstance(_quota_policy, Unset):
            quota_policy = UNSET
        else:
            quota_policy = ApplicationQuotaPolicy.from_dict(_quota_policy)

        integration_client = cls(
            id=id,
            tenant_id=tenant_id,
            service_identity_id=service_identity_id,
            client_id=client_id,
            name=name,
            description=description,
            client_type=client_type,
            grant_types=grant_types,
            redirect_uris=redirect_uris,
            allowed_origins=allowed_origins,
            scopes=scopes,
            token_endpoint_auth_method=token_endpoint_auth_method,
            status=status,
            state_version=state_version,
            created_by=created_by,
            disabled_by=disabled_by,
            disabled_at=disabled_at,
            created_at=created_at,
            updated_at=updated_at,
            jwks=jwks,
            network_policy=network_policy,
            quota_policy=quota_policy,
        )

        integration_client.additional_properties = d
        return integration_client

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
