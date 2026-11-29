from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RequestMCPDiscoveryRequest")


@_attrs_define
class RequestMCPDiscoveryRequest:
    """
    Attributes:
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        idempotency_key (str | Unset):
        workspace_id (str | Unset):
        workspace_agent_binding_id (str | Unset):
    """

    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        idempotency_key = self.idempotency_key

        workspace_id = self.workspace_id

        workspace_agent_binding_id = self.workspace_agent_binding_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        request_mcp_discovery_request = cls(
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            idempotency_key=idempotency_key,
            workspace_id=workspace_id,
            workspace_agent_binding_id=workspace_agent_binding_id,
        )

        request_mcp_discovery_request.additional_properties = d
        return request_mcp_discovery_request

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
