from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreatePolicyBindingRequest")


@_attrs_define
class CreatePolicyBindingRequest:
    """
    Attributes:
        scope_id (str | Unset):
        subject_kind (str | Unset):
        subject_id (str | Unset):
        role_id (str | Unset):
    """

    scope_id: str | Unset = UNSET
    subject_kind: str | Unset = UNSET
    subject_id: str | Unset = UNSET
    role_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope_id = self.scope_id

        subject_kind = self.subject_kind

        subject_id = self.subject_id

        role_id = self.role_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if subject_kind is not UNSET:
            field_dict["subject_kind"] = subject_kind
        if subject_id is not UNSET:
            field_dict["subject_id"] = subject_id
        if role_id is not UNSET:
            field_dict["role_id"] = role_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scope_id = d.pop("scope_id", UNSET)

        subject_kind = d.pop("subject_kind", UNSET)

        subject_id = d.pop("subject_id", UNSET)

        role_id = d.pop("role_id", UNSET)

        create_policy_binding_request = cls(
            scope_id=scope_id,
            subject_kind=subject_kind,
            subject_id=subject_id,
            role_id=role_id,
        )

        create_policy_binding_request.additional_properties = d
        return create_policy_binding_request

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
