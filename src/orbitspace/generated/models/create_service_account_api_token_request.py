from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateServiceAccountAPITokenRequest")


@_attrs_define
class CreateServiceAccountAPITokenRequest:
    """
    Attributes:
        identity_id (str | Unset):
        name (str | Unset):
        scopes (list[str] | Unset):
        ttl (str | Unset): Same lifetime and network policy as personal API tokens.
        expires_at (datetime.datetime | Unset):
        no_expiration (bool | Unset):
        allowed_ip_ranges (list[str] | Unset):
    """

    identity_id: str | Unset = UNSET
    name: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    ttl: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    no_expiration: bool | Unset = UNSET
    allowed_ip_ranges: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        name = self.name

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        ttl = self.ttl

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        no_expiration = self.no_expiration

        allowed_ip_ranges: list[str] | Unset = UNSET
        if not isinstance(self.allowed_ip_ranges, Unset):
            allowed_ip_ranges = self.allowed_ip_ranges

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if name is not UNSET:
            field_dict["name"] = name
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if ttl is not UNSET:
            field_dict["ttl"] = ttl
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if no_expiration is not UNSET:
            field_dict["no_expiration"] = no_expiration
        if allowed_ip_ranges is not UNSET:
            field_dict["allowed_ip_ranges"] = allowed_ip_ranges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        identity_id = d.pop("identity_id", UNSET)

        name = d.pop("name", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        ttl = d.pop("ttl", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        no_expiration = d.pop("no_expiration", UNSET)

        allowed_ip_ranges = cast(list[str], d.pop("allowed_ip_ranges", UNSET))

        create_service_account_api_token_request = cls(
            identity_id=identity_id,
            name=name,
            scopes=scopes,
            ttl=ttl,
            expires_at=expires_at,
            no_expiration=no_expiration,
            allowed_ip_ranges=allowed_ip_ranges,
        )

        create_service_account_api_token_request.additional_properties = d
        return create_service_account_api_token_request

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
