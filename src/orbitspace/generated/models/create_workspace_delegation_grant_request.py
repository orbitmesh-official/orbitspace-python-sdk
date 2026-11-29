from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateWorkspaceDelegationGrantRequest")


@_attrs_define
class CreateWorkspaceDelegationGrantRequest:
    """
    Attributes:
        target_workspace_id (str | Unset):
        source_workspace_id (str | Unset):
        target_workspace_agent_binding_id (str | Unset):
        max_depth (int | Unset):
        token_budget (str | Unset):
        cost_budget_microunits (str | Unset):
        compute_budget_ms (str | Unset):
        expires_at (datetime.datetime | Unset):
        cost_budget_currency (str | Unset):
    """

    target_workspace_id: str | Unset = UNSET
    source_workspace_id: str | Unset = UNSET
    target_workspace_agent_binding_id: str | Unset = UNSET
    max_depth: int | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_workspace_id = self.target_workspace_id

        source_workspace_id = self.source_workspace_id

        target_workspace_agent_binding_id = self.target_workspace_agent_binding_id

        max_depth = self.max_depth

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        cost_budget_currency = self.cost_budget_currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if target_workspace_id is not UNSET:
            field_dict["target_workspace_id"] = target_workspace_id
        if source_workspace_id is not UNSET:
            field_dict["source_workspace_id"] = source_workspace_id
        if target_workspace_agent_binding_id is not UNSET:
            field_dict["target_workspace_agent_binding_id"] = (
                target_workspace_agent_binding_id
            )
        if max_depth is not UNSET:
            field_dict["max_depth"] = max_depth
        if token_budget is not UNSET:
            field_dict["token_budget"] = token_budget
        if cost_budget_microunits is not UNSET:
            field_dict["cost_budget_microunits"] = cost_budget_microunits
        if compute_budget_ms is not UNSET:
            field_dict["compute_budget_ms"] = compute_budget_ms
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if cost_budget_currency is not UNSET:
            field_dict["cost_budget_currency"] = cost_budget_currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target_workspace_id = d.pop("target_workspace_id", UNSET)

        source_workspace_id = d.pop("source_workspace_id", UNSET)

        target_workspace_agent_binding_id = d.pop(
            "target_workspace_agent_binding_id", UNSET
        )

        max_depth = d.pop("max_depth", UNSET)

        token_budget = d.pop("token_budget", UNSET)

        cost_budget_microunits = d.pop("cost_budget_microunits", UNSET)

        compute_budget_ms = d.pop("compute_budget_ms", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        create_workspace_delegation_grant_request = cls(
            target_workspace_id=target_workspace_id,
            source_workspace_id=source_workspace_id,
            target_workspace_agent_binding_id=target_workspace_agent_binding_id,
            max_depth=max_depth,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            expires_at=expires_at,
            cost_budget_currency=cost_budget_currency,
        )

        create_workspace_delegation_grant_request.additional_properties = d
        return create_workspace_delegation_grant_request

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
