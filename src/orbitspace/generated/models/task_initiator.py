from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskInitiator")


@_attrs_define
class TaskInitiator:
    """
    Attributes:
        identity_id (str | Unset):
        display_name (str | Unset):
        kind (str | Unset):
        integration_client_id (str | Unset):
        source (str | Unset): chat, api, goal, workflow, delegation, or a2a.
    """

    identity_id: str | Unset = UNSET
    display_name: str | Unset = UNSET
    kind: str | Unset = UNSET
    integration_client_id: str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        display_name = self.display_name

        kind = self.kind

        integration_client_id = self.integration_client_id

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity_id is not UNSET:
            field_dict["identity_id"] = identity_id
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if kind is not UNSET:
            field_dict["kind"] = kind
        if integration_client_id is not UNSET:
            field_dict["integration_client_id"] = integration_client_id
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        identity_id = d.pop("identity_id", UNSET)

        display_name = d.pop("display_name", UNSET)

        kind = d.pop("kind", UNSET)

        integration_client_id = d.pop("integration_client_id", UNSET)

        source = d.pop("source", UNSET)

        task_initiator = cls(
            identity_id=identity_id,
            display_name=display_name,
            kind=kind,
            integration_client_id=integration_client_id,
            source=source,
        )

        task_initiator.additional_properties = d
        return task_initiator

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
