from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoalMaintenancePreauthorization")


@_attrs_define
class GoalMaintenancePreauthorization:
    """Caller-declared development authority, frozen with the Goal. This is not a
    model hint or a human decision for a later Tool Call. Production targets and
    security-boundary operations cannot be preauthorized through this message.

       Attributes:
           environment (str | Unset):
           tool_bindings (list[str] | Unset):
           repository_ref_prefixes (list[str] | Unset):
           deployment_keys (list[str] | Unset):
    """

    environment: str | Unset = UNSET
    tool_bindings: list[str] | Unset = UNSET
    repository_ref_prefixes: list[str] | Unset = UNSET
    deployment_keys: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment = self.environment

        tool_bindings: list[str] | Unset = UNSET
        if not isinstance(self.tool_bindings, Unset):
            tool_bindings = self.tool_bindings

        repository_ref_prefixes: list[str] | Unset = UNSET
        if not isinstance(self.repository_ref_prefixes, Unset):
            repository_ref_prefixes = self.repository_ref_prefixes

        deployment_keys: list[str] | Unset = UNSET
        if not isinstance(self.deployment_keys, Unset):
            deployment_keys = self.deployment_keys

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if environment is not UNSET:
            field_dict["environment"] = environment
        if tool_bindings is not UNSET:
            field_dict["tool_bindings"] = tool_bindings
        if repository_ref_prefixes is not UNSET:
            field_dict["repository_ref_prefixes"] = repository_ref_prefixes
        if deployment_keys is not UNSET:
            field_dict["deployment_keys"] = deployment_keys

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment = d.pop("environment", UNSET)

        tool_bindings = cast(list[str], d.pop("tool_bindings", UNSET))

        repository_ref_prefixes = cast(
            list[str], d.pop("repository_ref_prefixes", UNSET)
        )

        deployment_keys = cast(list[str], d.pop("deployment_keys", UNSET))

        goal_maintenance_preauthorization = cls(
            environment=environment,
            tool_bindings=tool_bindings,
            repository_ref_prefixes=repository_ref_prefixes,
            deployment_keys=deployment_keys,
        )

        goal_maintenance_preauthorization.additional_properties = d
        return goal_maintenance_preauthorization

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
