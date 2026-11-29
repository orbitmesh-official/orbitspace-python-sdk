from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.automation_adapter import AutomationAdapter
    from ..models.automation_result_adapter import AutomationResultAdapter


T = TypeVar("T", bound="ListAutomationAdaptersResponse")


@_attrs_define
class ListAutomationAdaptersResponse:
    """
    Attributes:
        ingress_adapters (list[AutomationAdapter] | Unset):
        target_adapters (list[str] | Unset):
        repository_adapters (list[str] | Unset):
        result_adapters (list[AutomationResultAdapter] | Unset):
    """

    ingress_adapters: list[AutomationAdapter] | Unset = UNSET
    target_adapters: list[str] | Unset = UNSET
    repository_adapters: list[str] | Unset = UNSET
    result_adapters: list[AutomationResultAdapter] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ingress_adapters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ingress_adapters, Unset):
            ingress_adapters = []
            for ingress_adapters_item_data in self.ingress_adapters:
                ingress_adapters_item = ingress_adapters_item_data.to_dict()
                ingress_adapters.append(ingress_adapters_item)

        target_adapters: list[str] | Unset = UNSET
        if not isinstance(self.target_adapters, Unset):
            target_adapters = self.target_adapters

        repository_adapters: list[str] | Unset = UNSET
        if not isinstance(self.repository_adapters, Unset):
            repository_adapters = self.repository_adapters

        result_adapters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.result_adapters, Unset):
            result_adapters = []
            for result_adapters_item_data in self.result_adapters:
                result_adapters_item = result_adapters_item_data.to_dict()
                result_adapters.append(result_adapters_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ingress_adapters is not UNSET:
            field_dict["ingress_adapters"] = ingress_adapters
        if target_adapters is not UNSET:
            field_dict["target_adapters"] = target_adapters
        if repository_adapters is not UNSET:
            field_dict["repository_adapters"] = repository_adapters
        if result_adapters is not UNSET:
            field_dict["result_adapters"] = result_adapters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automation_adapter import AutomationAdapter
        from ..models.automation_result_adapter import AutomationResultAdapter

        d = dict(src_dict)
        _ingress_adapters = d.pop("ingress_adapters", UNSET)
        ingress_adapters: list[AutomationAdapter] | Unset = UNSET
        if _ingress_adapters is not UNSET:
            ingress_adapters = []
            for ingress_adapters_item_data in _ingress_adapters:
                ingress_adapters_item = AutomationAdapter.from_dict(
                    ingress_adapters_item_data
                )

                ingress_adapters.append(ingress_adapters_item)

        target_adapters = cast(list[str], d.pop("target_adapters", UNSET))

        repository_adapters = cast(list[str], d.pop("repository_adapters", UNSET))

        _result_adapters = d.pop("result_adapters", UNSET)
        result_adapters: list[AutomationResultAdapter] | Unset = UNSET
        if _result_adapters is not UNSET:
            result_adapters = []
            for result_adapters_item_data in _result_adapters:
                result_adapters_item = AutomationResultAdapter.from_dict(
                    result_adapters_item_data
                )

                result_adapters.append(result_adapters_item)

        list_automation_adapters_response = cls(
            ingress_adapters=ingress_adapters,
            target_adapters=target_adapters,
            repository_adapters=repository_adapters,
            result_adapters=result_adapters,
        )

        list_automation_adapters_response.additional_properties = d
        return list_automation_adapters_response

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
