from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity_provider_group_mapping import IdentityProviderGroupMapping


T = TypeVar("T", bound="ListIdentityProviderGroupMappingsResponse")


@_attrs_define
class ListIdentityProviderGroupMappingsResponse:
    """
    Attributes:
        mappings (list[IdentityProviderGroupMapping] | Unset):
    """

    mappings: list[IdentityProviderGroupMapping] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mappings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mappings, Unset):
            mappings = []
            for mappings_item_data in self.mappings:
                mappings_item = mappings_item_data.to_dict()
                mappings.append(mappings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mappings is not UNSET:
            field_dict["mappings"] = mappings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identity_provider_group_mapping import (
            IdentityProviderGroupMapping,
        )

        d = dict(src_dict)
        _mappings = d.pop("mappings", UNSET)
        mappings: list[IdentityProviderGroupMapping] | Unset = UNSET
        if _mappings is not UNSET:
            mappings = []
            for mappings_item_data in _mappings:
                mappings_item = IdentityProviderGroupMapping.from_dict(
                    mappings_item_data
                )

                mappings.append(mappings_item)

        list_identity_provider_group_mappings_response = cls(
            mappings=mappings,
        )

        list_identity_provider_group_mappings_response.additional_properties = d
        return list_identity_provider_group_mappings_response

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
