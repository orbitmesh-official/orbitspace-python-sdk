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


T = TypeVar("T", bound="UpdateIntegrationClientRequest")


@_attrs_define
class UpdateIntegrationClientRequest:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        description (str | Unset):
        redirect_uris (list[str] | Unset):
        allowed_origins (list[str] | Unset):
        scopes (list[str] | Unset):
        expected_state_version (str | Unset):
        jwks (OAuthClientJWKSet | Unset):
        network_policy (IPAccessPolicy | Unset): Optional source restriction for machine clients; empty is unrestricted.
        quota_policy (ApplicationQuotaPolicy | Unset): UTC calendar-month limits. Zero inherits the tenant limit without
            adding
             an application limit. Every Agent Run, including delegates and retries,
             belongs to the initiating application. Cache tokens remain input tokens.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    redirect_uris: list[str] | Unset = UNSET
    allowed_origins: list[str] | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    jwks: OAuthClientJWKSet | Unset = UNSET
    network_policy: IPAccessPolicy | Unset = UNSET
    quota_policy: ApplicationQuotaPolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        redirect_uris: list[str] | Unset = UNSET
        if not isinstance(self.redirect_uris, Unset):
            redirect_uris = self.redirect_uris

        allowed_origins: list[str] | Unset = UNSET
        if not isinstance(self.allowed_origins, Unset):
            allowed_origins = self.allowed_origins

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        expected_state_version = self.expected_state_version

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
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if redirect_uris is not UNSET:
            field_dict["redirect_uris"] = redirect_uris
        if allowed_origins is not UNSET:
            field_dict["allowed_origins"] = allowed_origins
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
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

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        redirect_uris = cast(list[str], d.pop("redirect_uris", UNSET))

        allowed_origins = cast(list[str], d.pop("allowed_origins", UNSET))

        scopes = cast(list[str], d.pop("scopes", UNSET))

        expected_state_version = d.pop("expected_state_version", UNSET)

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

        update_integration_client_request = cls(
            id=id,
            name=name,
            description=description,
            redirect_uris=redirect_uris,
            allowed_origins=allowed_origins,
            scopes=scopes,
            expected_state_version=expected_state_version,
            jwks=jwks,
            network_policy=network_policy,
            quota_policy=quota_policy,
        )

        update_integration_client_request.additional_properties = d
        return update_integration_client_request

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
