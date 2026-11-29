from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_quota_policy import ApplicationQuotaPolicy
    from ..models.ip_access_policy import IPAccessPolicy
    from ..models.o_auth_client_jwk_set import OAuthClientJWKSet


T = TypeVar("T", bound="CreateIntegrationClientRequest")


@_attrs_define
class CreateIntegrationClientRequest:
    """
    Attributes:
        name (str | Unset):
        description (str | Unset):
        client_type (str | Unset):
        grant_types (list[str] | Unset):
        redirect_uris (list[str] | Unset):
        allowed_origins (list[str] | Unset):
        scopes (list[str] | Unset):
        token_endpoint_auth_method (str | Unset):
        service_identity_id (str | Unset):
        client_secret_ttl (str | Unset):
        jwks (OAuthClientJWKSet | Unset):
        network_policy (IPAccessPolicy | Unset): Optional source restriction for machine clients; empty is unrestricted.
        quota_policy (ApplicationQuotaPolicy | Unset): UTC calendar-month limits. Zero inherits the tenant limit without
            adding
             an application limit. Every Agent Run, including delegates and retries,
             belongs to the initiating application. Cache tokens remain input tokens.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    client_type: str | Unset = UNSET
    grant_types: list[str] | Unset = UNSET
    redirect_uris: list[str] | Unset = UNSET
    allowed_origins: list[str] | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    token_endpoint_auth_method: str | Unset = UNSET
    service_identity_id: str | Unset = UNSET
    client_secret_ttl: str | Unset = UNSET
    jwks: OAuthClientJWKSet | Unset = UNSET
    network_policy: IPAccessPolicy | Unset = UNSET
    quota_policy: ApplicationQuotaPolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        service_identity_id = self.service_identity_id

        client_secret_ttl = self.client_secret_ttl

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
        if service_identity_id is not UNSET:
            field_dict["service_identity_id"] = service_identity_id
        if client_secret_ttl is not UNSET:
            field_dict["client_secret_ttl"] = client_secret_ttl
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
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        client_type = d.pop("client_type", UNSET)

        grant_types = cast(list[str], d.pop("grant_types", UNSET))

        redirect_uris = cast(list[str], d.pop("redirect_uris", UNSET))

        allowed_origins = cast(list[str], d.pop("allowed_origins", UNSET))

        scopes = cast(list[str], d.pop("scopes", UNSET))

        token_endpoint_auth_method = d.pop("token_endpoint_auth_method", UNSET)

        service_identity_id = d.pop("service_identity_id", UNSET)

        client_secret_ttl = d.pop("client_secret_ttl", UNSET)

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

        create_integration_client_request = cls(
            name=name,
            description=description,
            client_type=client_type,
            grant_types=grant_types,
            redirect_uris=redirect_uris,
            allowed_origins=allowed_origins,
            scopes=scopes,
            token_endpoint_auth_method=token_endpoint_auth_method,
            service_identity_id=service_identity_id,
            client_secret_ttl=client_secret_ttl,
            jwks=jwks,
            network_policy=network_policy,
            quota_policy=quota_policy,
        )

        create_integration_client_request.additional_properties = d
        return create_integration_client_request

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
