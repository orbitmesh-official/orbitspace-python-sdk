from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationResultAdapter")


@_attrs_define
class AutomationResultAdapter:
    """
    Attributes:
        id (str | Unset):
        output_schema_json (str | Unset):
    """

    id: str | Unset = UNSET
    output_schema_json: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        output_schema_json = self.output_schema_json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if output_schema_json is not UNSET:
            field_dict["output_schema_json"] = output_schema_json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        output_schema_json = d.pop("output_schema_json", UNSET)

        automation_result_adapter = cls(
            id=id,
            output_schema_json=output_schema_json,
        )

        automation_result_adapter.additional_properties = d
        return automation_result_adapter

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
