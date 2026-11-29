from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemorySemanticExtractionPolicy")


@_attrs_define
class MemorySemanticExtractionPolicy:
    """Tenant-only opt-in. Omitted means no background model spend.

    Attributes:
        agent_version_id (str | Unset):
        environment_version_id (str | Unset):
        token_budget (str | Unset):
        cost_budget_microunits (str | Unset):
        compute_budget_ms (str | Unset):
        deadline_ms (str | Unset):
    """

    agent_version_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    deadline_ms: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_version_id = self.agent_version_id

        environment_version_id = self.environment_version_id

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        deadline_ms = self.deadline_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if token_budget is not UNSET:
            field_dict["token_budget"] = token_budget
        if cost_budget_microunits is not UNSET:
            field_dict["cost_budget_microunits"] = cost_budget_microunits
        if compute_budget_ms is not UNSET:
            field_dict["compute_budget_ms"] = compute_budget_ms
        if deadline_ms is not UNSET:
            field_dict["deadline_ms"] = deadline_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_version_id = d.pop("agent_version_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        token_budget = d.pop("token_budget", UNSET)

        cost_budget_microunits = d.pop("cost_budget_microunits", UNSET)

        compute_budget_ms = d.pop("compute_budget_ms", UNSET)

        deadline_ms = d.pop("deadline_ms", UNSET)

        memory_semantic_extraction_policy = cls(
            agent_version_id=agent_version_id,
            environment_version_id=environment_version_id,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            deadline_ms=deadline_ms,
        )

        memory_semantic_extraction_policy.additional_properties = d
        return memory_semantic_extraction_policy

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
