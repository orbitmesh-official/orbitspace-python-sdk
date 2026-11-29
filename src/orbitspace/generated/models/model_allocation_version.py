from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_allocation_configuration import ModelAllocationConfiguration


T = TypeVar("T", bound="ModelAllocationVersion")


@_attrs_define
class ModelAllocationVersion:
    """
    Attributes:
        id (str | Unset):
        version (str | Unset):
        configuration (ModelAllocationConfiguration | Unset):
        content_digest (str | Unset):
        reason (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    version: str | Unset = UNSET
    configuration: ModelAllocationConfiguration | Unset = UNSET
    content_digest: str | Unset = UNSET
    reason: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        version = self.version

        configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration, Unset):
            configuration = self.configuration.to_dict()

        content_digest = self.content_digest

        reason = self.reason

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if version is not UNSET:
            field_dict["version"] = version
        if configuration is not UNSET:
            field_dict["configuration"] = configuration
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if reason is not UNSET:
            field_dict["reason"] = reason
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_allocation_configuration import ModelAllocationConfiguration

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        version = d.pop("version", UNSET)

        _configuration = d.pop("configuration", UNSET)
        configuration: ModelAllocationConfiguration | Unset
        if isinstance(_configuration, Unset):
            configuration = UNSET
        else:
            configuration = ModelAllocationConfiguration.from_dict(_configuration)

        content_digest = d.pop("content_digest", UNSET)

        reason = d.pop("reason", UNSET)

        created_by = d.pop("created_by", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        model_allocation_version = cls(
            id=id,
            version=version,
            configuration=configuration,
            content_digest=content_digest,
            reason=reason,
            created_by=created_by,
            created_at=created_at,
        )

        model_allocation_version.additional_properties = d
        return model_allocation_version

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
