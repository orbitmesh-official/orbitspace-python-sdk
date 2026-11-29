from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OAuthClientJWK")


@_attrs_define
class OAuthClientJWK:
    """OAuthClientJWK is a public signing key registered by a confidential or
    machine client. OrbitSpace currently accepts RSA signing keys with
    alg=RS256. Private key material must never be sent in this message.

       Attributes:
           kid (str | Unset):
           kty (str | Unset):
           use (str | Unset):
           alg (str | Unset):
           n (str | Unset):
           e (str | Unset):
    """

    kid: str | Unset = UNSET
    kty: str | Unset = UNSET
    use: str | Unset = UNSET
    alg: str | Unset = UNSET
    n: str | Unset = UNSET
    e: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kid = self.kid

        kty = self.kty

        use = self.use

        alg = self.alg

        n = self.n

        e = self.e

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kid is not UNSET:
            field_dict["kid"] = kid
        if kty is not UNSET:
            field_dict["kty"] = kty
        if use is not UNSET:
            field_dict["use"] = use
        if alg is not UNSET:
            field_dict["alg"] = alg
        if n is not UNSET:
            field_dict["n"] = n
        if e is not UNSET:
            field_dict["e"] = e

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kid = d.pop("kid", UNSET)

        kty = d.pop("kty", UNSET)

        use = d.pop("use", UNSET)

        alg = d.pop("alg", UNSET)

        n = d.pop("n", UNSET)

        e = d.pop("e", UNSET)

        o_auth_client_jwk = cls(
            kid=kid,
            kty=kty,
            use=use,
            alg=alg,
            n=n,
            e=e,
        )

        o_auth_client_jwk.additional_properties = d
        return o_auth_client_jwk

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
