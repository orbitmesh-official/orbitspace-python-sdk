from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_allocation_version import ModelAllocationVersion


T = TypeVar("T", bound="ModelAllocation")


@_attrs_define
class ModelAllocation:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        name (str | Unset):
        credential_mode (str | Unset):
        status (str | Unset):
        is_default (bool | Unset):
        state_version (str | Unset):
        provider_registry_resource_id (str | Unset):
        current_version (ModelAllocationVersion | Unset):
        model_policy_ref (str | Unset):
        created_by (str | Unset):
        updated_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    name: str | Unset = UNSET
    credential_mode: str | Unset = UNSET
    status: str | Unset = UNSET
    is_default: bool | Unset = UNSET
    state_version: str | Unset = UNSET
    provider_registry_resource_id: str | Unset = UNSET
    current_version: ModelAllocationVersion | Unset = UNSET
    model_policy_ref: str | Unset = UNSET
    created_by: str | Unset = UNSET
    updated_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        name = self.name

        credential_mode = self.credential_mode

        status = self.status

        is_default = self.is_default

        state_version = self.state_version

        provider_registry_resource_id = self.provider_registry_resource_id

        current_version: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_version, Unset):
            current_version = self.current_version.to_dict()

        model_policy_ref = self.model_policy_ref

        created_by = self.created_by

        updated_by = self.updated_by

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
        if name is not UNSET:
            field_dict["name"] = name
        if credential_mode is not UNSET:
            field_dict["credential_mode"] = credential_mode
        if status is not UNSET:
            field_dict["status"] = status
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if provider_registry_resource_id is not UNSET:
            field_dict["provider_registry_resource_id"] = provider_registry_resource_id
        if current_version is not UNSET:
            field_dict["current_version"] = current_version
        if model_policy_ref is not UNSET:
            field_dict["model_policy_ref"] = model_policy_ref
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if updated_by is not UNSET:
            field_dict["updated_by"] = updated_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_allocation_version import ModelAllocationVersion

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        name = d.pop("name", UNSET)

        credential_mode = d.pop("credential_mode", UNSET)

        status = d.pop("status", UNSET)

        is_default = d.pop("is_default", UNSET)

        state_version = d.pop("state_version", UNSET)

        provider_registry_resource_id = d.pop("provider_registry_resource_id", UNSET)

        _current_version = d.pop("current_version", UNSET)
        current_version: ModelAllocationVersion | Unset
        if isinstance(_current_version, Unset):
            current_version = UNSET
        else:
            current_version = ModelAllocationVersion.from_dict(_current_version)

        model_policy_ref = d.pop("model_policy_ref", UNSET)

        created_by = d.pop("created_by", UNSET)

        updated_by = d.pop("updated_by", UNSET)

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

        model_allocation = cls(
            id=id,
            tenant_id=tenant_id,
            name=name,
            credential_mode=credential_mode,
            status=status,
            is_default=is_default,
            state_version=state_version,
            provider_registry_resource_id=provider_registry_resource_id,
            current_version=current_version,
            model_policy_ref=model_policy_ref,
            created_by=created_by,
            updated_by=updated_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        model_allocation.additional_properties = d
        return model_allocation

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
