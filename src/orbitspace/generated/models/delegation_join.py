from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delegation import Delegation
    from ..models.delegation_join_result import DelegationJoinResult


T = TypeVar("T", bound="DelegationJoin")


@_attrs_define
class DelegationJoin:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        parent_task_id (str | Unset):
        parent_run_id (str | Unset):
        delegation_ids (list[str] | Unset):
        result_policy (str | Unset):
        status (str | Unset):
        delegations (list[Delegation] | Unset):
        result (DelegationJoinResult | Unset):
        completed_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    parent_task_id: str | Unset = UNSET
    parent_run_id: str | Unset = UNSET
    delegation_ids: list[str] | Unset = UNSET
    result_policy: str | Unset = UNSET
    status: str | Unset = UNSET
    delegations: list[Delegation] | Unset = UNSET
    result: DelegationJoinResult | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        parent_task_id = self.parent_task_id

        parent_run_id = self.parent_run_id

        delegation_ids: list[str] | Unset = UNSET
        if not isinstance(self.delegation_ids, Unset):
            delegation_ids = self.delegation_ids

        result_policy = self.result_policy

        status = self.status

        delegations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.delegations, Unset):
            delegations = []
            for delegations_item_data in self.delegations:
                delegations_item = delegations_item_data.to_dict()
                delegations.append(delegations_item)

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if parent_task_id is not UNSET:
            field_dict["parent_task_id"] = parent_task_id
        if parent_run_id is not UNSET:
            field_dict["parent_run_id"] = parent_run_id
        if delegation_ids is not UNSET:
            field_dict["delegation_ids"] = delegation_ids
        if result_policy is not UNSET:
            field_dict["result_policy"] = result_policy
        if status is not UNSET:
            field_dict["status"] = status
        if delegations is not UNSET:
            field_dict["delegations"] = delegations
        if result is not UNSET:
            field_dict["result"] = result
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delegation import Delegation
        from ..models.delegation_join_result import DelegationJoinResult

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        parent_task_id = d.pop("parent_task_id", UNSET)

        parent_run_id = d.pop("parent_run_id", UNSET)

        delegation_ids = cast(list[str], d.pop("delegation_ids", UNSET))

        result_policy = d.pop("result_policy", UNSET)

        status = d.pop("status", UNSET)

        _delegations = d.pop("delegations", UNSET)
        delegations: list[Delegation] | Unset = UNSET
        if _delegations is not UNSET:
            delegations = []
            for delegations_item_data in _delegations:
                delegations_item = Delegation.from_dict(delegations_item_data)

                delegations.append(delegations_item)

        _result = d.pop("result", UNSET)
        result: DelegationJoinResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = DelegationJoinResult.from_dict(_result)

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = isoparse(_completed_at)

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

        delegation_join = cls(
            id=id,
            tenant_id=tenant_id,
            parent_task_id=parent_task_id,
            parent_run_id=parent_run_id,
            delegation_ids=delegation_ids,
            result_policy=result_policy,
            status=status,
            delegations=delegations,
            result=result,
            completed_at=completed_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        delegation_join.additional_properties = d
        return delegation_join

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
