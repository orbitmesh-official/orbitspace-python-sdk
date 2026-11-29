from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InspectMCPOAuthResponse")


@_attrs_define
class InspectMCPOAuthResponse:
    """
    Attributes:
        issuers (list[str] | Unset):
        scopes (list[str] | Unset):
        required_scopes (list[str] | Unset):
        resource (str | Unset):
        redirect_uri (str | Unset):
        client_metadata_uri (str | Unset):
        selected_issuer (str | Unset):
    """

    issuers: list[str] | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    required_scopes: list[str] | Unset = UNSET
    resource: str | Unset = UNSET
    redirect_uri: str | Unset = UNSET
    client_metadata_uri: str | Unset = UNSET
    selected_issuer: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        issuers: list[str] | Unset = UNSET
        if not isinstance(self.issuers, Unset):
            issuers = self.issuers

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        required_scopes: list[str] | Unset = UNSET
        if not isinstance(self.required_scopes, Unset):
            required_scopes = self.required_scopes

        resource = self.resource

        redirect_uri = self.redirect_uri

        client_metadata_uri = self.client_metadata_uri

        selected_issuer = self.selected_issuer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if issuers is not UNSET:
            field_dict["issuers"] = issuers
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if required_scopes is not UNSET:
            field_dict["required_scopes"] = required_scopes
        if resource is not UNSET:
            field_dict["resource"] = resource
        if redirect_uri is not UNSET:
            field_dict["redirect_uri"] = redirect_uri
        if client_metadata_uri is not UNSET:
            field_dict["client_metadata_uri"] = client_metadata_uri
        if selected_issuer is not UNSET:
            field_dict["selected_issuer"] = selected_issuer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        issuers = cast(list[str], d.pop("issuers", UNSET))

        scopes = cast(list[str], d.pop("scopes", UNSET))

        required_scopes = cast(list[str], d.pop("required_scopes", UNSET))

        resource = d.pop("resource", UNSET)

        redirect_uri = d.pop("redirect_uri", UNSET)

        client_metadata_uri = d.pop("client_metadata_uri", UNSET)

        selected_issuer = d.pop("selected_issuer", UNSET)

        inspect_mcpo_auth_response = cls(
            issuers=issuers,
            scopes=scopes,
            required_scopes=required_scopes,
            resource=resource,
            redirect_uri=redirect_uri,
            client_metadata_uri=client_metadata_uri,
            selected_issuer=selected_issuer,
        )

        inspect_mcpo_auth_response.additional_properties = d
        return inspect_mcpo_auth_response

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
