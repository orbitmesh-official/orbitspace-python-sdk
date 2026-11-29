from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelCredentialBinding")


@_attrs_define
class ModelCredentialBinding:
    """
    Attributes:
        secret_ref (str | Unset):
        env_name (str | Unset):
        header_name (str | Unset):
        value_prefix (str | Unset):
    """

    secret_ref: str | Unset = UNSET
    env_name: str | Unset = UNSET
    header_name: str | Unset = UNSET
    value_prefix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        secret_ref = self.secret_ref

        env_name = self.env_name

        header_name = self.header_name

        value_prefix = self.value_prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if secret_ref is not UNSET:
            field_dict["secret_ref"] = secret_ref
        if env_name is not UNSET:
            field_dict["env_name"] = env_name
        if header_name is not UNSET:
            field_dict["header_name"] = header_name
        if value_prefix is not UNSET:
            field_dict["value_prefix"] = value_prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        secret_ref = d.pop("secret_ref", UNSET)

        env_name = d.pop("env_name", UNSET)

        header_name = d.pop("header_name", UNSET)

        value_prefix = d.pop("value_prefix", UNSET)

        model_credential_binding = cls(
            secret_ref=secret_ref,
            env_name=env_name,
            header_name=header_name,
            value_prefix=value_prefix,
        )

        model_credential_binding.additional_properties = d
        return model_credential_binding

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
