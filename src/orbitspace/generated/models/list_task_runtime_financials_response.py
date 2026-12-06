from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_financials import RuntimeFinancials


T = TypeVar("T", bound="ListTaskRuntimeFinancialsResponse")


@_attrs_define
class ListTaskRuntimeFinancialsResponse:
    """
    Attributes:
        tasks (list[RuntimeFinancials] | Unset):
    """

    tasks: list[RuntimeFinancials] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tasks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tasks, Unset):
            tasks = []
            for tasks_item_data in self.tasks:
                tasks_item = tasks_item_data.to_dict()
                tasks.append(tasks_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tasks is not UNSET:
            field_dict["tasks"] = tasks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_financials import RuntimeFinancials

        d = dict(src_dict)
        _tasks = d.pop("tasks", UNSET)
        tasks: list[RuntimeFinancials] | Unset = UNSET
        if _tasks is not UNSET:
            tasks = []
            for tasks_item_data in _tasks:
                tasks_item = RuntimeFinancials.from_dict(tasks_item_data)

                tasks.append(tasks_item)

        list_task_runtime_financials_response = cls(
            tasks=tasks,
        )

        list_task_runtime_financials_response.additional_properties = d
        return list_task_runtime_financials_response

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
