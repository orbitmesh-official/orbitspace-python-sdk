from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BeginMCPOAuthRequest")


@_attrs_define
class BeginMCPOAuthRequest:
    """
    Attributes:
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        issuer (str | Unset):
        scopes (list[str] | Unset):
        project_consent (bool | Unset): Explicit consent to share this authorization with this project's Agents.
    """

    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    issuer: str | Unset = UNSET
    scopes: list[str] | Unset = UNSET
    project_consent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        issuer = self.issuer

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        project_consent = self.project_consent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if project_consent is not UNSET:
            field_dict["project_consent"] = project_consent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        issuer = d.pop("issuer", UNSET)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        project_consent = d.pop("project_consent", UNSET)

        begin_mcpo_auth_request = cls(
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            issuer=issuer,
            scopes=scopes,
            project_consent=project_consent,
        )

        begin_mcpo_auth_request.additional_properties = d
        return begin_mcpo_auth_request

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
