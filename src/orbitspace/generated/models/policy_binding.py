from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyBinding")


@_attrs_define
class PolicyBinding:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        scope_id (str | Unset):
        subject_kind (str | Unset):
        subject_id (str | Unset):
        role_id (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    scope_id: str | Unset = UNSET
    subject_kind: str | Unset = UNSET
    subject_id: str | Unset = UNSET
    role_id: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        scope_id = self.scope_id

        subject_kind = self.subject_kind

        subject_id = self.subject_id

        role_id = self.role_id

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
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if subject_kind is not UNSET:
            field_dict["subject_kind"] = subject_kind
        if subject_id is not UNSET:
            field_dict["subject_id"] = subject_id
        if role_id is not UNSET:
            field_dict["role_id"] = role_id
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

        scope_id = d.pop("scope_id", UNSET)

        subject_kind = d.pop("subject_kind", UNSET)

        subject_id = d.pop("subject_id", UNSET)

        role_id = d.pop("role_id", UNSET)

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

        policy_binding = cls(
            id=id,
            tenant_id=tenant_id,
            scope_id=scope_id,
            subject_kind=subject_kind,
            subject_id=subject_id,
            role_id=role_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        policy_binding.additional_properties = d
        return policy_binding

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
