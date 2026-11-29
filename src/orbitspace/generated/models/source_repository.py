from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceRepository")


@_attrs_define
class SourceRepository:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        connection_id (str | Unset):
        name (str | Unset):
        remote_url (str | Unset):
        canonical_url (str | Unset):
        default_ref (str | Unset):
        default_commit (str | Unset):
        verification_status (str | Unset):
        last_verified_at (datetime.datetime | Unset):
        last_error (str | Unset):
        created_by (str | Unset):
        archived_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    name: str | Unset = UNSET
    remote_url: str | Unset = UNSET
    canonical_url: str | Unset = UNSET
    default_ref: str | Unset = UNSET
    default_commit: str | Unset = UNSET
    verification_status: str | Unset = UNSET
    last_verified_at: datetime.datetime | Unset = UNSET
    last_error: str | Unset = UNSET
    created_by: str | Unset = UNSET
    archived_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        connection_id = self.connection_id

        name = self.name

        remote_url = self.remote_url

        canonical_url = self.canonical_url

        default_ref = self.default_ref

        default_commit = self.default_commit

        verification_status = self.verification_status

        last_verified_at: str | Unset = UNSET
        if not isinstance(self.last_verified_at, Unset):
            last_verified_at = self.last_verified_at.isoformat()

        last_error = self.last_error

        created_by = self.created_by

        archived_at: str | Unset = UNSET
        if not isinstance(self.archived_at, Unset):
            archived_at = self.archived_at.isoformat()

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
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if name is not UNSET:
            field_dict["name"] = name
        if remote_url is not UNSET:
            field_dict["remote_url"] = remote_url
        if canonical_url is not UNSET:
            field_dict["canonical_url"] = canonical_url
        if default_ref is not UNSET:
            field_dict["default_ref"] = default_ref
        if default_commit is not UNSET:
            field_dict["default_commit"] = default_commit
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status
        if last_verified_at is not UNSET:
            field_dict["last_verified_at"] = last_verified_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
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

        connection_id = d.pop("connection_id", UNSET)

        name = d.pop("name", UNSET)

        remote_url = d.pop("remote_url", UNSET)

        canonical_url = d.pop("canonical_url", UNSET)

        default_ref = d.pop("default_ref", UNSET)

        default_commit = d.pop("default_commit", UNSET)

        verification_status = d.pop("verification_status", UNSET)

        _last_verified_at = d.pop("last_verified_at", UNSET)
        last_verified_at: datetime.datetime | Unset
        if isinstance(_last_verified_at, Unset):
            last_verified_at = UNSET
        else:
            last_verified_at = isoparse(_last_verified_at)

        last_error = d.pop("last_error", UNSET)

        created_by = d.pop("created_by", UNSET)

        _archived_at = d.pop("archived_at", UNSET)
        archived_at: datetime.datetime | Unset
        if isinstance(_archived_at, Unset):
            archived_at = UNSET
        else:
            archived_at = isoparse(_archived_at)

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

        source_repository = cls(
            id=id,
            tenant_id=tenant_id,
            connection_id=connection_id,
            name=name,
            remote_url=remote_url,
            canonical_url=canonical_url,
            default_ref=default_ref,
            default_commit=default_commit,
            verification_status=verification_status,
            last_verified_at=last_verified_at,
            last_error=last_error,
            created_by=created_by,
            archived_at=archived_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        source_repository.additional_properties = d
        return source_repository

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
