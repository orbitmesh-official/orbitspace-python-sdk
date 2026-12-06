from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commercial_limit import CommercialLimit


T = TypeVar("T", bound="TeamOwnershipAllowance")


@_attrs_define
class TeamOwnershipAllowance:
    """
    Attributes:
        policy_key (str | Unset):
        limit (CommercialLimit | Unset): Explicit platform limit. limited + zero denies admission; unlimited has no
            numeric ceiling.
        owned (str | Unset):
    """

    policy_key: str | Unset = UNSET
    limit: CommercialLimit | Unset = UNSET
    owned: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_key = self.policy_key

        limit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limit, Unset):
            limit = self.limit.to_dict()

        owned = self.owned

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_key is not UNSET:
            field_dict["policy_key"] = policy_key
        if limit is not UNSET:
            field_dict["limit"] = limit
        if owned is not UNSET:
            field_dict["owned"] = owned

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commercial_limit import CommercialLimit

        d = dict(src_dict)
        policy_key = d.pop("policy_key", UNSET)

        _limit = d.pop("limit", UNSET)
        limit: CommercialLimit | Unset
        if isinstance(_limit, Unset):
            limit = UNSET
        else:
            limit = CommercialLimit.from_dict(_limit)

        owned = d.pop("owned", UNSET)

        team_ownership_allowance = cls(
            policy_key=policy_key,
            limit=limit,
            owned=owned,
        )

        team_ownership_allowance.additional_properties = d
        return team_ownership_allowance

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
