from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSourceRepositoryRequest")


@_attrs_define
class CreateSourceRepositoryRequest:
    """
    Attributes:
        connection_id (str | Unset):
        name (str | Unset):
        remote_url (str | Unset):
        default_ref (str | Unset):
    """

    connection_id: str | Unset = UNSET
    name: str | Unset = UNSET
    remote_url: str | Unset = UNSET
    default_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        name = self.name

        remote_url = self.remote_url

        default_ref = self.default_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if name is not UNSET:
            field_dict["name"] = name
        if remote_url is not UNSET:
            field_dict["remote_url"] = remote_url
        if default_ref is not UNSET:
            field_dict["default_ref"] = default_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = d.pop("connection_id", UNSET)

        name = d.pop("name", UNSET)

        remote_url = d.pop("remote_url", UNSET)

        default_ref = d.pop("default_ref", UNSET)

        create_source_repository_request = cls(
            connection_id=connection_id,
            name=name,
            remote_url=remote_url,
            default_ref=default_ref,
        )

        create_source_repository_request.additional_properties = d
        return create_source_repository_request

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
