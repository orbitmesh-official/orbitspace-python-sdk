from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AcceptRuntimeBillingPolicyRequest")


@_attrs_define
class AcceptRuntimeBillingPolicyRequest:
    """A tenant Owner session accepts one immutable quote for future Runs. Existing
    Runs retain their price and consent evidence when approval is later revoked.

       Attributes:
           id (str | Unset):
           accepted (bool | Unset):
           expected_version (str | Unset):
    """

    id: str | Unset = UNSET
    accepted: bool | Unset = UNSET
    expected_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        accepted = self.accepted

        expected_version = self.expected_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if accepted is not UNSET:
            field_dict["accepted"] = accepted
        if expected_version is not UNSET:
            field_dict["expected_version"] = expected_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        accepted = d.pop("accepted", UNSET)

        expected_version = d.pop("expected_version", UNSET)

        accept_runtime_billing_policy_request = cls(
            id=id,
            accepted=accepted,
            expected_version=expected_version,
        )

        accept_runtime_billing_policy_request.additional_properties = d
        return accept_runtime_billing_policy_request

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
