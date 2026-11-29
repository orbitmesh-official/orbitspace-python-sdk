from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookResource")


@_attrs_define
class WebhookResource:
    """
    Attributes:
        id (str | Unset):
        resource_type (str | Unset):
        label (str | Unset):
        workspace_id (str | Unset):
    """

    id: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    label: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        resource_type = self.resource_type

        label = self.label

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if label is not UNSET:
            field_dict["label"] = label
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        resource_type = d.pop("resource_type", UNSET)

        label = d.pop("label", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        webhook_resource = cls(
            id=id,
            resource_type=resource_type,
            label=label,
            workspace_id=workspace_id,
        )

        webhook_resource.additional_properties = d
        return webhook_resource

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
