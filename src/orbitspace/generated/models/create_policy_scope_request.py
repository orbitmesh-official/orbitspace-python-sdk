from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreatePolicyScopeRequest")


@_attrs_define
class CreatePolicyScopeRequest:
    """
    Attributes:
        kind (str | Unset):
        parent_id (str | Unset):
        slug (str | Unset):
        display_name (str | Unset):
    """

    kind: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    slug: str | Unset = UNSET
    display_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        parent_id = self.parent_id

        slug = self.slug

        display_name = self.display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if slug is not UNSET:
            field_dict["slug"] = slug
        if display_name is not UNSET:
            field_dict["display_name"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind", UNSET)

        parent_id = d.pop("parent_id", UNSET)

        slug = d.pop("slug", UNSET)

        display_name = d.pop("display_name", UNSET)

        create_policy_scope_request = cls(
            kind=kind,
            parent_id=parent_id,
            slug=slug,
            display_name=display_name,
        )

        create_policy_scope_request.additional_properties = d
        return create_policy_scope_request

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
