from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProvisionWebhookSubscriptionRequest")


@_attrs_define
class ProvisionWebhookSubscriptionRequest:
    """
    Attributes:
        policy_scope_id (str | Unset):
        name (str | Unset):
        endpoint_url (str | Unset):
        event_types (list[str] | Unset):
        secret_ref (str | Unset):
        deployment_id (str | Unset):
        goal_id (str | Unset):
        tenant_wide (bool | Unset):
        workspace_id (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
    """

    policy_scope_id: str | Unset = UNSET
    name: str | Unset = UNSET
    endpoint_url: str | Unset = UNSET
    event_types: list[str] | Unset = UNSET
    secret_ref: str | Unset = UNSET
    deployment_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    tenant_wide: bool | Unset = UNSET
    workspace_id: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_scope_id = self.policy_scope_id

        name = self.name

        endpoint_url = self.endpoint_url

        event_types: list[str] | Unset = UNSET
        if not isinstance(self.event_types, Unset):
            event_types = self.event_types

        secret_ref = self.secret_ref

        deployment_id = self.deployment_id

        goal_id = self.goal_id

        tenant_wide = self.tenant_wide

        workspace_id = self.workspace_id

        resource_type = self.resource_type

        resource_id = self.resource_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if name is not UNSET:
            field_dict["name"] = name
        if endpoint_url is not UNSET:
            field_dict["endpoint_url"] = endpoint_url
        if event_types is not UNSET:
            field_dict["event_types"] = event_types
        if secret_ref is not UNSET:
            field_dict["secret_ref"] = secret_ref
        if deployment_id is not UNSET:
            field_dict["deployment_id"] = deployment_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if tenant_wide is not UNSET:
            field_dict["tenant_wide"] = tenant_wide
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        policy_scope_id = d.pop("policy_scope_id", UNSET)

        name = d.pop("name", UNSET)

        endpoint_url = d.pop("endpoint_url", UNSET)

        event_types = cast(list[str], d.pop("event_types", UNSET))

        secret_ref = d.pop("secret_ref", UNSET)

        deployment_id = d.pop("deployment_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        tenant_wide = d.pop("tenant_wide", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        resource_type = d.pop("resource_type", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        provision_webhook_subscription_request = cls(
            policy_scope_id=policy_scope_id,
            name=name,
            endpoint_url=endpoint_url,
            event_types=event_types,
            secret_ref=secret_ref,
            deployment_id=deployment_id,
            goal_id=goal_id,
            tenant_wide=tenant_wide,
            workspace_id=workspace_id,
            resource_type=resource_type,
            resource_id=resource_id,
        )

        provision_webhook_subscription_request.additional_properties = d
        return provision_webhook_subscription_request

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
