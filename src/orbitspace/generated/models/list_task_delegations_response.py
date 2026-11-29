from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delegation import Delegation


T = TypeVar("T", bound="ListTaskDelegationsResponse")


@_attrs_define
class ListTaskDelegationsResponse:
    """
    Attributes:
        delegations (list[Delegation] | Unset):
        next_page_token (str | Unset):
    """

    delegations: list[Delegation] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delegations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.delegations, Unset):
            delegations = []
            for delegations_item_data in self.delegations:
                delegations_item = delegations_item_data.to_dict()
                delegations.append(delegations_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if delegations is not UNSET:
            field_dict["delegations"] = delegations
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delegation import Delegation

        d = dict(src_dict)
        _delegations = d.pop("delegations", UNSET)
        delegations: list[Delegation] | Unset = UNSET
        if _delegations is not UNSET:
            delegations = []
            for delegations_item_data in _delegations:
                delegations_item = Delegation.from_dict(delegations_item_data)

                delegations.append(delegations_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_task_delegations_response = cls(
            delegations=delegations,
            next_page_token=next_page_token,
        )

        list_task_delegations_response.additional_properties = d
        return list_task_delegations_response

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
