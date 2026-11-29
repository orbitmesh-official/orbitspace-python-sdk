from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Automation")


@_attrs_define
class Automation:
    """
    Attributes:
        id (str | Unset):
        source_id (str | Unset):
        policy_scope_id (str | Unset):
        name (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        current_version_id (str | Unset):
        current_version (int | Unset):
        definition_json (str | Unset): Immutable server-pinned definition, including exact target revision.
        input_mapping_json (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    source_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    name: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    current_version_id: str | Unset = UNSET
    current_version: int | Unset = UNSET
    definition_json: str | Unset = UNSET
    input_mapping_json: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source_id = self.source_id

        policy_scope_id = self.policy_scope_id

        name = self.name

        status = self.status

        state_version = self.state_version

        current_version_id = self.current_version_id

        current_version = self.current_version

        definition_json = self.definition_json

        input_mapping_json = self.input_mapping_json

        created_by = self.created_by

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
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if current_version_id is not UNSET:
            field_dict["current_version_id"] = current_version_id
        if current_version is not UNSET:
            field_dict["current_version"] = current_version
        if definition_json is not UNSET:
            field_dict["definition_json"] = definition_json
        if input_mapping_json is not UNSET:
            field_dict["input_mapping_json"] = input_mapping_json
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        source_id = d.pop("source_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        name = d.pop("name", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        current_version_id = d.pop("current_version_id", UNSET)

        current_version = d.pop("current_version", UNSET)

        definition_json = d.pop("definition_json", UNSET)

        input_mapping_json = d.pop("input_mapping_json", UNSET)

        created_by = d.pop("created_by", UNSET)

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

        automation = cls(
            id=id,
            source_id=source_id,
            policy_scope_id=policy_scope_id,
            name=name,
            status=status,
            state_version=state_version,
            current_version_id=current_version_id,
            current_version=current_version,
            definition_json=definition_json,
            input_mapping_json=input_mapping_json,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        automation.additional_properties = d
        return automation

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
