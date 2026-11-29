from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProvisionIdentityRequest")


@_attrs_define
class ProvisionIdentityRequest:
    """
    Attributes:
        kind (str | Unset):
        issuer (str | Unset):
        subject (str | Unset):
        display_name (str | Unset):
        email (str | Unset):
        role (str | Unset):
    """

    kind: str | Unset = UNSET
    issuer: str | Unset = UNSET
    subject: str | Unset = UNSET
    display_name: str | Unset = UNSET
    email: str | Unset = UNSET
    role: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        issuer = self.issuer

        subject = self.subject

        display_name = self.display_name

        email = self.email

        role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if subject is not UNSET:
            field_dict["subject"] = subject
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if email is not UNSET:
            field_dict["email"] = email
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind", UNSET)

        issuer = d.pop("issuer", UNSET)

        subject = d.pop("subject", UNSET)

        display_name = d.pop("display_name", UNSET)

        email = d.pop("email", UNSET)

        role = d.pop("role", UNSET)

        provision_identity_request = cls(
            kind=kind,
            issuer=issuer,
            subject=subject,
            display_name=display_name,
            email=email,
            role=role,
        )

        provision_identity_request.additional_properties = d
        return provision_identity_request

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
