from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_manifest import EnvironmentManifest
    from ..models.resolved_registry_reference import ResolvedRegistryReference


T = TypeVar("T", bound="EnvironmentVersion")


@_attrs_define
class EnvironmentVersion:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        agent_environment_id (str | Unset):
        version (str | Unset):
        schema_version (str | Unset):
        content_digest (str | Unset):
        manifest (EnvironmentManifest | Unset):
        created_at (datetime.datetime | Unset):
        resolution_graph (list[ResolvedRegistryReference] | Unset):
        aggregate_digest (str | Unset):
        policy_scope_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    agent_environment_id: str | Unset = UNSET
    version: str | Unset = UNSET
    schema_version: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    manifest: EnvironmentManifest | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    resolution_graph: list[ResolvedRegistryReference] | Unset = UNSET
    aggregate_digest: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        agent_environment_id = self.agent_environment_id

        version = self.version

        schema_version = self.schema_version

        content_digest = self.content_digest

        manifest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manifest, Unset):
            manifest = self.manifest.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        resolution_graph: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resolution_graph, Unset):
            resolution_graph = []
            for resolution_graph_item_data in self.resolution_graph:
                resolution_graph_item = resolution_graph_item_data.to_dict()
                resolution_graph.append(resolution_graph_item)

        aggregate_digest = self.aggregate_digest

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if agent_environment_id is not UNSET:
            field_dict["agent_environment_id"] = agent_environment_id
        if version is not UNSET:
            field_dict["version"] = version
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if manifest is not UNSET:
            field_dict["manifest"] = manifest
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if resolution_graph is not UNSET:
            field_dict["resolution_graph"] = resolution_graph
        if aggregate_digest is not UNSET:
            field_dict["aggregate_digest"] = aggregate_digest
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_manifest import EnvironmentManifest
        from ..models.resolved_registry_reference import ResolvedRegistryReference

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        agent_environment_id = d.pop("agent_environment_id", UNSET)

        version = d.pop("version", UNSET)

        schema_version = d.pop("schema_version", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        _manifest = d.pop("manifest", UNSET)
        manifest: EnvironmentManifest | Unset
        if isinstance(_manifest, Unset):
            manifest = UNSET
        else:
            manifest = EnvironmentManifest.from_dict(_manifest)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _resolution_graph = d.pop("resolution_graph", UNSET)
        resolution_graph: list[ResolvedRegistryReference] | Unset = UNSET
        if _resolution_graph is not UNSET:
            resolution_graph = []
            for resolution_graph_item_data in _resolution_graph:
                resolution_graph_item = ResolvedRegistryReference.from_dict(
                    resolution_graph_item_data
                )

                resolution_graph.append(resolution_graph_item)

        aggregate_digest = d.pop("aggregate_digest", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        environment_version = cls(
            id=id,
            tenant_id=tenant_id,
            agent_environment_id=agent_environment_id,
            version=version,
            schema_version=schema_version,
            content_digest=content_digest,
            manifest=manifest,
            created_at=created_at,
            resolution_graph=resolution_graph,
            aggregate_digest=aggregate_digest,
            policy_scope_id=policy_scope_id,
        )

        environment_version.additional_properties = d
        return environment_version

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
