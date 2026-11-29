from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceDelegationGrant")


@_attrs_define
class WorkspaceDelegationGrant:
    """Explicit target-Workspace consent for one stable Agent binding. Zero budget
    values mean unlimited; each child Delegation may only narrow these bounds.

       Attributes:
           id (str | Unset):
           tenant_id (str | Unset):
           source_workspace_id (str | Unset):
           target_workspace_id (str | Unset):
           target_workspace_agent_binding_id (str | Unset):
           max_depth (int | Unset):
           token_budget (str | Unset):
           cost_budget_microunits (str | Unset):
           compute_budget_ms (str | Unset):
           expires_at (datetime.datetime | Unset):
           status (str | Unset):
           state_version (str | Unset):
           created_by (str | Unset):
           revoked_by (str | Unset):
           revoked_at (datetime.datetime | Unset):
           created_at (datetime.datetime | Unset):
           updated_at (datetime.datetime | Unset):
           cost_budget_currency (str | Unset): Per admitted delegation subtree, not a shared grant lifetime balance.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    source_workspace_id: str | Unset = UNSET
    target_workspace_id: str | Unset = UNSET
    target_workspace_agent_binding_id: str | Unset = UNSET
    max_depth: int | Unset = UNSET
    token_budget: str | Unset = UNSET
    cost_budget_microunits: str | Unset = UNSET
    compute_budget_ms: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    created_by: str | Unset = UNSET
    revoked_by: str | Unset = UNSET
    revoked_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        source_workspace_id = self.source_workspace_id

        target_workspace_id = self.target_workspace_id

        target_workspace_agent_binding_id = self.target_workspace_agent_binding_id

        max_depth = self.max_depth

        token_budget = self.token_budget

        cost_budget_microunits = self.cost_budget_microunits

        compute_budget_ms = self.compute_budget_ms

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        status = self.status

        state_version = self.state_version

        created_by = self.created_by

        revoked_by = self.revoked_by

        revoked_at: str | Unset = UNSET
        if not isinstance(self.revoked_at, Unset):
            revoked_at = self.revoked_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        cost_budget_currency = self.cost_budget_currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if source_workspace_id is not UNSET:
            field_dict["source_workspace_id"] = source_workspace_id
        if target_workspace_id is not UNSET:
            field_dict["target_workspace_id"] = target_workspace_id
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
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if revoked_by is not UNSET:
            field_dict["revoked_by"] = revoked_by
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if cost_budget_currency is not UNSET:
            field_dict["cost_budget_currency"] = cost_budget_currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        source_workspace_id = d.pop("source_workspace_id", UNSET)

        target_workspace_id = d.pop("target_workspace_id", UNSET)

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

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        created_by = d.pop("created_by", UNSET)

        revoked_by = d.pop("revoked_by", UNSET)

        _revoked_at = d.pop("revoked_at", UNSET)
        revoked_at: datetime.datetime | Unset
        if isinstance(_revoked_at, Unset):
            revoked_at = UNSET
        else:
            revoked_at = isoparse(_revoked_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        cost_budget_currency = d.pop("cost_budget_currency", UNSET)

        workspace_delegation_grant = cls(
            id=id,
            tenant_id=tenant_id,
            source_workspace_id=source_workspace_id,
            target_workspace_id=target_workspace_id,
            target_workspace_agent_binding_id=target_workspace_agent_binding_id,
            max_depth=max_depth,
            token_budget=token_budget,
            cost_budget_microunits=cost_budget_microunits,
            compute_budget_ms=compute_budget_ms,
            expires_at=expires_at,
            status=status,
            state_version=state_version,
            created_by=created_by,
            revoked_by=revoked_by,
            revoked_at=revoked_at,
            created_at=created_at,
            updated_at=updated_at,
            cost_budget_currency=cost_budget_currency,
        )

        workspace_delegation_grant.additional_properties = d
        return workspace_delegation_grant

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
