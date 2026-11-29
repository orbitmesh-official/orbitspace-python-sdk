from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity_provider_config import IdentityProviderConfig


T = TypeVar("T", bound="CreateIdentityProviderRequest")


@_attrs_define
class CreateIdentityProviderRequest:
    """
    Attributes:
        slug (str | Unset):
        protocol (str | Unset):
        config (IdentityProviderConfig | Unset):
    """

    slug: str | Unset = UNSET
    protocol: str | Unset = UNSET
    config: IdentityProviderConfig | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slug = self.slug

        protocol = self.protocol

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slug is not UNSET:
            field_dict["slug"] = slug
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identity_provider_config import IdentityProviderConfig

        d = dict(src_dict)
        slug = d.pop("slug", UNSET)

        protocol = d.pop("protocol", UNSET)

        _config = d.pop("config", UNSET)
        config: IdentityProviderConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = IdentityProviderConfig.from_dict(_config)

        create_identity_provider_request = cls(
            slug=slug,
            protocol=protocol,
            config=config,
        )

        create_identity_provider_request.additional_properties = d
        return create_identity_provider_request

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
