from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSourceControlProviderCredentialRequest")


@_attrs_define
class UpdateSourceControlProviderCredentialRequest:
    """
    Attributes:
        id (str | Unset):
        provider_api_credential_binding_reference (str | Unset): Required when clear is false and accepted only on
            write.
        expected_provider_api_credential_generation (str | Unset):
        clear (bool | Unset):
    """

    id: str | Unset = UNSET
    provider_api_credential_binding_reference: str | Unset = UNSET
    expected_provider_api_credential_generation: str | Unset = UNSET
    clear: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider_api_credential_binding_reference = (
            self.provider_api_credential_binding_reference
        )

        expected_provider_api_credential_generation = (
            self.expected_provider_api_credential_generation
        )

        clear = self.clear

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if provider_api_credential_binding_reference is not UNSET:
            field_dict["provider_api_credential_binding_reference"] = (
                provider_api_credential_binding_reference
            )
        if expected_provider_api_credential_generation is not UNSET:
            field_dict["expected_provider_api_credential_generation"] = (
                expected_provider_api_credential_generation
            )
        if clear is not UNSET:
            field_dict["clear"] = clear

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        provider_api_credential_binding_reference = d.pop(
            "provider_api_credential_binding_reference", UNSET
        )

        expected_provider_api_credential_generation = d.pop(
            "expected_provider_api_credential_generation", UNSET
        )

        clear = d.pop("clear", UNSET)

        update_source_control_provider_credential_request = cls(
            id=id,
            provider_api_credential_binding_reference=provider_api_credential_binding_reference,
            expected_provider_api_credential_generation=expected_provider_api_credential_generation,
            clear=clear,
        )

        update_source_control_provider_credential_request.additional_properties = d
        return update_source_control_provider_credential_request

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
