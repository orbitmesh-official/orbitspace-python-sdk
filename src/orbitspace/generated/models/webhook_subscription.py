from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookSubscription")


@_attrs_define
class WebhookSubscription:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        policy_scope_id (str | Unset):
        name (str | Unset):
        endpoint_url (str | Unset):
        event_types (list[str] | Unset):
        secret_ref (str | Unset):
        deployment_id (str | Unset):
        status (str | Unset):
        state_version (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        goal_id (str | Unset):
        previous_key_valid_until (datetime.datetime | Unset):
        tenant_wide (bool | Unset):
        workspace_id (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    name: str | Unset = UNSET
    endpoint_url: str | Unset = UNSET
    event_types: list[str] | Unset = UNSET
    secret_ref: str | Unset = UNSET
    deployment_id: str | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    goal_id: str | Unset = UNSET
    previous_key_valid_until: datetime.datetime | Unset = UNSET
    tenant_wide: bool | Unset = UNSET
    workspace_id: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        policy_scope_id = self.policy_scope_id

        name = self.name

        endpoint_url = self.endpoint_url

        event_types: list[str] | Unset = UNSET
        if not isinstance(self.event_types, Unset):
            event_types = self.event_types

        secret_ref = self.secret_ref

        deployment_id = self.deployment_id

        status = self.status

        state_version = self.state_version

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        goal_id = self.goal_id

        previous_key_valid_until: str | Unset = UNSET
        if not isinstance(self.previous_key_valid_until, Unset):
            previous_key_valid_until = self.previous_key_valid_until.isoformat()

        tenant_wide = self.tenant_wide

        workspace_id = self.workspace_id

        resource_type = self.resource_type

        resource_id = self.resource_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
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
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if previous_key_valid_until is not UNSET:
            field_dict["previous_key_valid_until"] = previous_key_valid_until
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
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        name = d.pop("name", UNSET)

        endpoint_url = d.pop("endpoint_url", UNSET)

        event_types = cast(list[str], d.pop("event_types", UNSET))

        secret_ref = d.pop("secret_ref", UNSET)

        deployment_id = d.pop("deployment_id", UNSET)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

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

        goal_id = d.pop("goal_id", UNSET)

        _previous_key_valid_until = d.pop("previous_key_valid_until", UNSET)
        previous_key_valid_until: datetime.datetime | Unset
        if isinstance(_previous_key_valid_until, Unset):
            previous_key_valid_until = UNSET
        else:
            previous_key_valid_until = isoparse(_previous_key_valid_until)

        tenant_wide = d.pop("tenant_wide", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        resource_type = d.pop("resource_type", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        webhook_subscription = cls(
            id=id,
            tenant_id=tenant_id,
            policy_scope_id=policy_scope_id,
            name=name,
            endpoint_url=endpoint_url,
            event_types=event_types,
            secret_ref=secret_ref,
            deployment_id=deployment_id,
            status=status,
            state_version=state_version,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            goal_id=goal_id,
            previous_key_valid_until=previous_key_valid_until,
            tenant_wide=tenant_wide,
            workspace_id=workspace_id,
            resource_type=resource_type,
            resource_id=resource_id,
        )

        webhook_subscription.additional_properties = d
        return webhook_subscription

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
