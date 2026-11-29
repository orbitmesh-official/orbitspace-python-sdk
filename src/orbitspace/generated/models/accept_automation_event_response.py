from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.automation_event_receipt import AutomationEventReceipt


T = TypeVar("T", bound="AcceptAutomationEventResponse")


@_attrs_define
class AcceptAutomationEventResponse:
    """
    Attributes:
        receipt (AutomationEventReceipt | Unset):
        duplicate (bool | Unset):
    """

    receipt: AutomationEventReceipt | Unset = UNSET
    duplicate: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        receipt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.receipt, Unset):
            receipt = self.receipt.to_dict()

        duplicate = self.duplicate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if receipt is not UNSET:
            field_dict["receipt"] = receipt
        if duplicate is not UNSET:
            field_dict["duplicate"] = duplicate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automation_event_receipt import AutomationEventReceipt

        d = dict(src_dict)
        _receipt = d.pop("receipt", UNSET)
        receipt: AutomationEventReceipt | Unset
        if isinstance(_receipt, Unset):
            receipt = UNSET
        else:
            receipt = AutomationEventReceipt.from_dict(_receipt)

        duplicate = d.pop("duplicate", UNSET)

        accept_automation_event_response = cls(
            receipt=receipt,
            duplicate=duplicate,
        )

        accept_automation_event_response.additional_properties = d
        return accept_automation_event_response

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
