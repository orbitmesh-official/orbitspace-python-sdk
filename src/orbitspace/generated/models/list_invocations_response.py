from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invocation import Invocation


T = TypeVar("T", bound="ListInvocationsResponse")


@_attrs_define
class ListInvocationsResponse:
    """
    Attributes:
        invocations (list[Invocation] | Unset):
        next_page_token (str | Unset):
    """

    invocations: list[Invocation] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invocations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invocations, Unset):
            invocations = []
            for invocations_item_data in self.invocations:
                invocations_item = invocations_item_data.to_dict()
                invocations.append(invocations_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invocations is not UNSET:
            field_dict["invocations"] = invocations
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invocation import Invocation

        d = dict(src_dict)
        _invocations = d.pop("invocations", UNSET)
        invocations: list[Invocation] | Unset = UNSET
        if _invocations is not UNSET:
            invocations = []
            for invocations_item_data in _invocations:
                invocations_item = Invocation.from_dict(invocations_item_data)

                invocations.append(invocations_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_invocations_response = cls(
            invocations=invocations,
            next_page_token=next_page_token,
        )

        list_invocations_response.additional_properties = d
        return list_invocations_response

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
