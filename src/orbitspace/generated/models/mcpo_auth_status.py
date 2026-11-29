from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="MCPOAuthStatus")


@_attrs_define
class MCPOAuthStatus:
    """
    Attributes:
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        status (str | Unset):
        generation (str | Unset):
        issuer (str | Unset):
        resource (str | Unset):
        scopes (list[str] | Unset):
        access_expires_at (datetime.datetime | Unset):
        authorized_at (datetime.datetime | Unset):
        authorized_by (str | Unset):
        error_code (str | Unset):
        remote_revocation (str | Unset):
    """

    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    status: str | Unset = UNSET
    generation: str | Unset = UNSET
    issuer: str | Unset = UNSET
    resource: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    access_expires_at: datetime.datetime | Unset = UNSET
    authorized_at: datetime.datetime | Unset = UNSET
    authorized_by: str | Unset = UNSET
    error_code: str | Unset = UNSET
    remote_revocation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        status = self.status

        generation = self.generation

        issuer = self.issuer

        resource = self.resource

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        access_expires_at: str | Unset = UNSET
        if not isinstance(self.access_expires_at, Unset):
            access_expires_at = self.access_expires_at.isoformat()

        authorized_at: str | Unset = UNSET
        if not isinstance(self.authorized_at, Unset):
            authorized_at = self.authorized_at.isoformat()

        authorized_by = self.authorized_by

        error_code = self.error_code

        remote_revocation = self.remote_revocation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if status is not UNSET:
            field_dict["status"] = status
        if generation is not UNSET:
            field_dict["generation"] = generation
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if resource is not UNSET:
            field_dict["resource"] = resource
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if access_expires_at is not UNSET:
            field_dict["access_expires_at"] = access_expires_at
        if authorized_at is not UNSET:
            field_dict["authorized_at"] = authorized_at
        if authorized_by is not UNSET:
            field_dict["authorized_by"] = authorized_by
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if remote_revocation is not UNSET:
            field_dict["remote_revocation"] = remote_revocation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        status = d.pop("status", UNSET)

        generation = d.pop("generation", UNSET)

        issuer = d.pop("issuer", UNSET)

        resource = d.pop("resource", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        _access_expires_at = d.pop("access_expires_at", UNSET)
        access_expires_at: datetime.datetime | Unset
        if isinstance(_access_expires_at, Unset):
            access_expires_at = UNSET
        else:
            access_expires_at = isoparse(_access_expires_at)

        _authorized_at = d.pop("authorized_at", UNSET)
        authorized_at: datetime.datetime | Unset
        if isinstance(_authorized_at, Unset):
            authorized_at = UNSET
        else:
            authorized_at = isoparse(_authorized_at)

        authorized_by = d.pop("authorized_by", UNSET)

        error_code = d.pop("error_code", UNSET)

        remote_revocation = d.pop("remote_revocation", UNSET)

        mcpo_auth_status = cls(
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            status=status,
            generation=generation,
            issuer=issuer,
            resource=resource,
            scopes=scopes,
            access_expires_at=access_expires_at,
            authorized_at=authorized_at,
            authorized_by=authorized_by,
            error_code=error_code,
            remote_revocation=remote_revocation,
        )

        mcpo_auth_status.additional_properties = d
        return mcpo_auth_status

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
