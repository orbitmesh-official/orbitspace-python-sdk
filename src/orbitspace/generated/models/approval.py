from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="Approval")


@_attrs_define
class Approval:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        tool_call_id (str | Unset):
        provider_call_id (str | Unset):
        kind (str | Unset):
        request_json (str | Unset):
        request_hash (str | Unset):
        status (str | Unset):
        decision (str | Unset):
        decided_by (str | Unset):
        expires_at (datetime.datetime | Unset):
        decided_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        scope_task_id (str | Unset):
        delegation_approval_policy (str | Unset):
        policy_scope_id (str | Unset):
        request_summary (str | Unset):
        manual_decision_required (bool | Unset): True when an immutable policy forbids system auto-approval for this
             specific Tool request.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    tool_call_id: str | Unset = UNSET
    provider_call_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    request_json: str | Unset = UNSET
    request_hash: str | Unset = UNSET
    status: str | Unset = UNSET
    decision: str | Unset = UNSET
    decided_by: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    scope_task_id: str | Unset = UNSET
    delegation_approval_policy: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    request_summary: str | Unset = UNSET
    manual_decision_required: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        task_id = self.task_id

        run_id = self.run_id

        tool_call_id = self.tool_call_id

        provider_call_id = self.provider_call_id

        kind = self.kind

        request_json = self.request_json

        request_hash = self.request_hash

        status = self.status

        decision = self.decision

        decided_by = self.decided_by

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        scope_task_id = self.scope_task_id

        delegation_approval_policy = self.delegation_approval_policy

        policy_scope_id = self.policy_scope_id

        request_summary = self.request_summary

        manual_decision_required = self.manual_decision_required

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if tool_call_id is not UNSET:
            field_dict["tool_call_id"] = tool_call_id
        if provider_call_id is not UNSET:
            field_dict["provider_call_id"] = provider_call_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if request_json is not UNSET:
            field_dict["request_json"] = request_json
        if request_hash is not UNSET:
            field_dict["request_hash"] = request_hash
        if status is not UNSET:
            field_dict["status"] = status
        if decision is not UNSET:
            field_dict["decision"] = decision
        if decided_by is not UNSET:
            field_dict["decided_by"] = decided_by
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if scope_task_id is not UNSET:
            field_dict["scope_task_id"] = scope_task_id
        if delegation_approval_policy is not UNSET:
            field_dict["delegation_approval_policy"] = delegation_approval_policy
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if request_summary is not UNSET:
            field_dict["request_summary"] = request_summary
        if manual_decision_required is not UNSET:
            field_dict["manual_decision_required"] = manual_decision_required

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        tool_call_id = d.pop("tool_call_id", UNSET)

        provider_call_id = d.pop("provider_call_id", UNSET)

        kind = d.pop("kind", UNSET)

        request_json = d.pop("request_json", UNSET)

        request_hash = d.pop("request_hash", UNSET)

        status = d.pop("status", UNSET)

        decision = d.pop("decision", UNSET)

        decided_by = d.pop("decided_by", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        _decided_at = d.pop("decided_at", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at, Unset):
            decided_at = UNSET
        else:
            decided_at = isoparse(_decided_at)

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

        scope_task_id = d.pop("scope_task_id", UNSET)

        delegation_approval_policy = d.pop("delegation_approval_policy", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        request_summary = d.pop("request_summary", UNSET)

        manual_decision_required = d.pop("manual_decision_required", UNSET)

        approval = cls(
            id=id,
            tenant_id=tenant_id,
            task_id=task_id,
            run_id=run_id,
            tool_call_id=tool_call_id,
            provider_call_id=provider_call_id,
            kind=kind,
            request_json=request_json,
            request_hash=request_hash,
            status=status,
            decision=decision,
            decided_by=decided_by,
            expires_at=expires_at,
            decided_at=decided_at,
            created_at=created_at,
            updated_at=updated_at,
            scope_task_id=scope_task_id,
            delegation_approval_policy=delegation_approval_policy,
            policy_scope_id=policy_scope_id,
            request_summary=request_summary,
            manual_decision_required=manual_decision_required,
        )

        approval.additional_properties = d
        return approval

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
