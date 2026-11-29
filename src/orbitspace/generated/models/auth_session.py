from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthSession")


@_attrs_define
class AuthSession:
    """
    Attributes:
        id (str | Unset):
        client_type (str | Unset):
        device_name (str | Unset):
        user_agent (str | Unset):
        ip_address (str | Unset):
        access_expires_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
        last_seen_at (datetime.datetime | Unset):
        revoked_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        audience (str | Unset): Immutable session use; a platform session cannot select a tenant.
    """

    id: str | Unset = UNSET
    client_type: str | Unset = UNSET
    device_name: str | Unset = UNSET
    user_agent: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    access_expires_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    audience: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        client_type = self.client_type

        device_name = self.device_name

        user_agent = self.user_agent

        ip_address = self.ip_address

        access_expires_at: str | Unset = UNSET
        if not isinstance(self.access_expires_at, Unset):
            access_expires_at = self.access_expires_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        audience = self.audience

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if client_type is not UNSET:
            field_dict["client_type"] = client_type
        if device_name is not UNSET:
            field_dict["device_name"] = device_name
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if access_expires_at is not UNSET:
            field_dict["access_expires_at"] = access_expires_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if audience is not UNSET:
            field_dict["audience"] = audience

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        client_type = d.pop("client_type", UNSET)

        device_name = d.pop("device_name", UNSET)

        user_agent = d.pop("user_agent", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        _access_expires_at = d.pop("access_expires_at", UNSET)
        access_expires_at: datetime.datetime | Unset
        if isinstance(_access_expires_at, Unset):
            access_expires_at = UNSET
        else:
            access_expires_at = isoparse(_access_expires_at)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = isoparse(_last_seen_at)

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

        audience = d.pop("audience", UNSET)

        auth_session = cls(
            id=id,
            client_type=client_type,
            device_name=device_name,
            user_agent=user_agent,
            ip_address=ip_address,
            access_expires_at=access_expires_at,
            expires_at=expires_at,
            last_seen_at=last_seen_at,
            revoked_at=revoked_at,
            created_at=created_at,
            audience=audience,
        )

        auth_session.additional_properties = d
        return auth_session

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
