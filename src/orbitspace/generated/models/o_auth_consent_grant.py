from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="OAuthConsentGrant")


@_attrs_define
class OAuthConsentGrant:
    """OAuthConsentGrant is an application-safe projection of durable delegated
    access. It never contains authorization codes, access tokens or refresh
    tokens. Revoking it invalidates every token for the same user, client and
    resource audience.

       Attributes:
           id (str | Unset):
           tenant_id (str | Unset):
           integration_client_id (str | Unset):
           identity_id (str | Unset):
           audience (str | Unset):
           scopes (list[str] | Unset):
           status (str | Unset):
           auth_time (datetime.datetime | Unset):
           expires_at (datetime.datetime | Unset):
           revoked_at (datetime.datetime | Unset):
           created_at (datetime.datetime | Unset):
           updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    integration_client_id: str | Unset = UNSET
    identity_id: str | Unset = UNSET
    audience: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    status: str | Unset = UNSET
    auth_time: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        integration_client_id = self.integration_client_id

        identity_id = self.identity_id

        audience = self.audience

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        status = self.status

        auth_time: str | Unset = UNSET
        if not isinstance(self.auth_time, Unset):
            auth_time = self.auth_time.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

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
        if integration_client_id is not UNSET:
            field_dict["integration_client_id"] = integration_client_id
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if audience is not UNSET:
            field_dict["audience"] = audience
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if status is not UNSET:
            field_dict["status"] = status
        if auth_time is not UNSET:
            field_dict["auth_time"] = auth_time
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        integration_client_id = d.pop("integration_client_id", UNSET)

        identity_id = d.pop("identity_id", UNSET)

        audience = d.pop("audience", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        status = d.pop("status", UNSET)

        _auth_time = d.pop("auth_time", UNSET)
        auth_time: datetime.datetime | Unset
        if isinstance(_auth_time, Unset):
            auth_time = UNSET
        else:
            auth_time = isoparse(_auth_time)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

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

        o_auth_consent_grant = cls(
            id=id,
            tenant_id=tenant_id,
            integration_client_id=integration_client_id,
            identity_id=identity_id,
            audience=audience,
            scopes=scopes,
            status=status,
            auth_time=auth_time,
            expires_at=expires_at,
            revoked_at=revoked_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        o_auth_consent_grant.additional_properties = d
        return o_auth_consent_grant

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
