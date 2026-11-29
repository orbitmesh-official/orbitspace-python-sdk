from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.registry_resource_presentation import RegistryResourcePresentation


T = TypeVar("T", bound="RegistryResource")


@_attrs_define
class RegistryResource:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        scope (str | Unset):
        kind (str | Unset):
        name (str | Unset):
        description (str | Unset):
        archived_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        policy_scope_id (str | Unset):
        presentation (RegistryResourcePresentation | Unset): Observed display metadata from the latest successful
            discovery. This is
             not Registry configuration and does not alter immutable connection versions.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    scope: str | Unset = UNSET
    kind: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    archived_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    presentation: RegistryResourcePresentation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        scope = self.scope

        kind = self.kind

        name = self.name

        description = self.description

        archived_at: str | Unset = UNSET
        if not isinstance(self.archived_at, Unset):
            archived_at = self.archived_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        policy_scope_id = self.policy_scope_id

        presentation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.presentation, Unset):
            presentation = self.presentation.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if presentation is not UNSET:
            field_dict["presentation"] = presentation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.registry_resource_presentation import RegistryResourcePresentation

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        scope = d.pop("scope", UNSET)

        kind = d.pop("kind", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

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

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        _presentation = d.pop("presentation", UNSET)
        presentation: RegistryResourcePresentation | Unset
        if isinstance(_presentation, Unset):
            presentation = UNSET
        else:
            presentation = RegistryResourcePresentation.from_dict(_presentation)

        registry_resource = cls(
            id=id,
            tenant_id=tenant_id,
            scope=scope,
            kind=kind,
            name=name,
            description=description,
            archived_at=archived_at,
            created_at=created_at,
            updated_at=updated_at,
            policy_scope_id=policy_scope_id,
            presentation=presentation,
        )

        registry_resource.additional_properties = d
        return registry_resource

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
