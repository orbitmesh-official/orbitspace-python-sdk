from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoalDeploymentTarget")


@_attrs_define
class GoalDeploymentTarget:
    """Immutable production destination and optimistic concurrency precondition.
    An empty expected_current_release_id means a first deployment; it must not
    replace an existing instance. Omission of this message preserves legacy Goals.

       Attributes:
           deployment_key (str | Unset):
           expected_current_release_id (str | Unset):
    """

    deployment_key: str | Unset = UNSET
    expected_current_release_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployment_key = self.deployment_key

        expected_current_release_id = self.expected_current_release_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deployment_key is not UNSET:
            field_dict["deployment_key"] = deployment_key
        if expected_current_release_id is not UNSET:
            field_dict["expected_current_release_id"] = expected_current_release_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deployment_key = d.pop("deployment_key", UNSET)

        expected_current_release_id = d.pop("expected_current_release_id", UNSET)

        goal_deployment_target = cls(
            deployment_key=deployment_key,
            expected_current_release_id=expected_current_release_id,
        )

        goal_deployment_target.additional_properties = d
        return goal_deployment_target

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
