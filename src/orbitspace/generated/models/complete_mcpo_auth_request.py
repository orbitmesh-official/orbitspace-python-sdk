from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CompleteMCPOAuthRequest")


@_attrs_define
class CompleteMCPOAuthRequest:
    """
    Attributes:
        state (str | Unset):
        code (str | Unset):
        issuer (str | Unset):
        error (str | Unset):
    """

    state: str | Unset = UNSET
    code: str | Unset = UNSET
    issuer: str | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state

        code = self.code

        issuer = self.issuer

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if code is not UNSET:
            field_dict["code"] = code
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = d.pop("state", UNSET)

        code = d.pop("code", UNSET)

        issuer = d.pop("issuer", UNSET)

        error = d.pop("error", UNSET)

        complete_mcpo_auth_request = cls(
            state=state,
            code=code,
            issuer=issuer,
            error=error,
        )

        complete_mcpo_auth_request.additional_properties = d
        return complete_mcpo_auth_request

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
