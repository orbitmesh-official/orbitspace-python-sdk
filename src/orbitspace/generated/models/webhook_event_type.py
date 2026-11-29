from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookEventType")


@_attrs_define
class WebhookEventType:
    """
    Attributes:
        id (str | Unset):
        label (str | Unset):
        description (str | Unset):
        example_json (str | Unset):
        family (str | Unset):
        required_permission (str | Unset):
        resource_types (list[str] | Unset):
        tenant_only (bool | Unset):
    """

    id: str | Unset = UNSET
    label: str | Unset = UNSET
    description: str | Unset = UNSET
    example_json: str | Unset = UNSET
    family: str | Unset = UNSET
    required_permission: str | Unset = UNSET
    resource_types: list[str] | Unset = UNSET
    tenant_only: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label = self.label

        description = self.description

        example_json = self.example_json

        family = self.family

        required_permission = self.required_permission

        resource_types: list[str] | Unset = UNSET
        if not isinstance(self.resource_types, Unset):
            resource_types = self.resource_types

        tenant_only = self.tenant_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if description is not UNSET:
            field_dict["description"] = description
        if example_json is not UNSET:
            field_dict["example_json"] = example_json
        if family is not UNSET:
            field_dict["family"] = family
        if required_permission is not UNSET:
            field_dict["required_permission"] = required_permission
        if resource_types is not UNSET:
            field_dict["resource_types"] = resource_types
        if tenant_only is not UNSET:
            field_dict["tenant_only"] = tenant_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        label = d.pop("label", UNSET)

        description = d.pop("description", UNSET)

        example_json = d.pop("example_json", UNSET)

        family = d.pop("family", UNSET)

        required_permission = d.pop("required_permission", UNSET)

        resource_types = cast(list[str], d.pop("resource_types", UNSET))

        tenant_only = d.pop("tenant_only", UNSET)

        webhook_event_type = cls(
            id=id,
            label=label,
            description=description,
            example_json=example_json,
            family=family,
            required_permission=required_permission,
            resource_types=resource_types,
            tenant_only=tenant_only,
        )

        webhook_event_type.additional_properties = d
        return webhook_event_type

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
