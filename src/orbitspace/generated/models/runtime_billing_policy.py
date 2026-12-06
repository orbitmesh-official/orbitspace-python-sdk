from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_billing_configuration import RuntimeBillingConfiguration


T = TypeVar("T", bound="RuntimeBillingPolicy")


@_attrs_define
class RuntimeBillingPolicy:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        resource_id (str | Unset):
        resource_kind (str | Unset):
        resource_name (str | Unset):
        version (str | Unset):
        configuration (RuntimeBillingConfiguration | Unset):
        content_digest (str | Unset):
        reason (str | Unset):
        created_at (datetime.datetime | Unset):
        accepted (bool | Unset):
        acceptance_version (str | Unset):
        accepted_by (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_kind: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    version: str | Unset = UNSET
    configuration: RuntimeBillingConfiguration | Unset = UNSET
    content_digest: str | Unset = UNSET
    reason: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    accepted: bool | Unset = UNSET
    acceptance_version: str | Unset = UNSET
    accepted_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        resource_id = self.resource_id

        resource_kind = self.resource_kind

        resource_name = self.resource_name

        version = self.version

        configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration, Unset):
            configuration = self.configuration.to_dict()

        content_digest = self.content_digest

        reason = self.reason

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        accepted = self.accepted

        acceptance_version = self.acceptance_version

        accepted_by = self.accepted_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_kind is not UNSET:
            field_dict["resource_kind"] = resource_kind
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if version is not UNSET:
            field_dict["version"] = version
        if configuration is not UNSET:
            field_dict["configuration"] = configuration
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if reason is not UNSET:
            field_dict["reason"] = reason
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if accepted is not UNSET:
            field_dict["accepted"] = accepted
        if acceptance_version is not UNSET:
            field_dict["acceptance_version"] = acceptance_version
        if accepted_by is not UNSET:
            field_dict["accepted_by"] = accepted_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_billing_configuration import RuntimeBillingConfiguration

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        resource_kind = d.pop("resource_kind", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        version = d.pop("version", UNSET)

        _configuration = d.pop("configuration", UNSET)
        configuration: RuntimeBillingConfiguration | Unset
        if isinstance(_configuration, Unset):
            configuration = UNSET
        else:
            configuration = RuntimeBillingConfiguration.from_dict(_configuration)

        content_digest = d.pop("content_digest", UNSET)

        reason = d.pop("reason", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        accepted = d.pop("accepted", UNSET)

        acceptance_version = d.pop("acceptance_version", UNSET)

        accepted_by = d.pop("accepted_by", UNSET)

        runtime_billing_policy = cls(
            id=id,
            tenant_id=tenant_id,
            resource_id=resource_id,
            resource_kind=resource_kind,
            resource_name=resource_name,
            version=version,
            configuration=configuration,
            content_digest=content_digest,
            reason=reason,
            created_at=created_at,
            accepted=accepted,
            acceptance_version=acceptance_version,
            accepted_by=accepted_by,
        )

        runtime_billing_policy.additional_properties = d
        return runtime_billing_policy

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
