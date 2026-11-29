from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcp_discovery_catalog import MCPDiscoveryCatalog


T = TypeVar("T", bound="MCPDiscovery")


@_attrs_define
class MCPDiscovery:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        policy_scope_id (str | Unset):
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        configuration_digest (str | Unset):
        status (str | Unset):
        attempt (str | Unset):
        catalog_digest (str | Unset):
        catalog (MCPDiscoveryCatalog | Unset):
        error_code (str | Unset):
        error_message (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        completed_at (datetime.datetime | Unset):
        task_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    configuration_digest: str | Unset = UNSET
    status: str | Unset = UNSET
    attempt: str | Unset = UNSET
    catalog_digest: str | Unset = UNSET
    catalog: MCPDiscoveryCatalog | Unset = UNSET
    error_code: str | Unset = UNSET
    error_message: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    task_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        policy_scope_id = self.policy_scope_id

        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        configuration_digest = self.configuration_digest

        status = self.status

        attempt = self.attempt

        catalog_digest = self.catalog_digest

        catalog: dict[str, Any] | Unset = UNSET
        if not isinstance(self.catalog, Unset):
            catalog = self.catalog.to_dict()

        error_code = self.error_code

        error_message = self.error_message

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        task_id = self.task_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if configuration_digest is not UNSET:
            field_dict["configuration_digest"] = configuration_digest
        if status is not UNSET:
            field_dict["status"] = status
        if attempt is not UNSET:
            field_dict["attempt"] = attempt
        if catalog_digest is not UNSET:
            field_dict["catalog_digest"] = catalog_digest
        if catalog is not UNSET:
            field_dict["catalog"] = catalog
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if task_id is not UNSET:
            field_dict["task_id"] = task_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcp_discovery_catalog import MCPDiscoveryCatalog

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        configuration_digest = d.pop("configuration_digest", UNSET)

        status = d.pop("status", UNSET)

        attempt = d.pop("attempt", UNSET)

        catalog_digest = d.pop("catalog_digest", UNSET)

        _catalog = d.pop("catalog", UNSET)
        catalog: MCPDiscoveryCatalog | Unset
        if isinstance(_catalog, Unset):
            catalog = UNSET
        else:
            catalog = MCPDiscoveryCatalog.from_dict(_catalog)

        error_code = d.pop("error_code", UNSET)

        error_message = d.pop("error_message", UNSET)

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

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = isoparse(_completed_at)

        task_id = d.pop("task_id", UNSET)

        mcp_discovery = cls(
            id=id,
            tenant_id=tenant_id,
            policy_scope_id=policy_scope_id,
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            configuration_digest=configuration_digest,
            status=status,
            attempt=attempt,
            catalog_digest=catalog_digest,
            catalog=catalog,
            error_code=error_code,
            error_message=error_message,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            completed_at=completed_at,
            task_id=task_id,
        )

        mcp_discovery.additional_properties = d
        return mcp_discovery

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
