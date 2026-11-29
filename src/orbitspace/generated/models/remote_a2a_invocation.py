from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RemoteA2AInvocation")


@_attrs_define
class RemoteA2AInvocation:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        remote_agent_id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        tool_call_id (str | Unset):
        message_id (str | Unset):
        requested_context_id (str | Unset):
        remote_task_id (str | Unset):
        remote_context_id (str | Unset):
        status (str | Unset):
        response_json (str | Unset):
        last_error (str | Unset):
        attempt_count (int | Unset):
        state_version (str | Unset):
        deadline (datetime.datetime | Unset):
        completed_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        requested_task_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    remote_agent_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    tool_call_id: str | Unset = UNSET
    message_id: str | Unset = UNSET
    requested_context_id: str | Unset = UNSET
    remote_task_id: str | Unset = UNSET
    remote_context_id: str | Unset = UNSET
    status: str | Unset = UNSET
    response_json: str | Unset = UNSET
    last_error: str | Unset = UNSET
    attempt_count: int | Unset = UNSET
    state_version: str | Unset = UNSET
    deadline: datetime.datetime | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    requested_task_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        remote_agent_id = self.remote_agent_id

        task_id = self.task_id

        run_id = self.run_id

        tool_call_id = self.tool_call_id

        message_id = self.message_id

        requested_context_id = self.requested_context_id

        remote_task_id = self.remote_task_id

        remote_context_id = self.remote_context_id

        status = self.status

        response_json = self.response_json

        last_error = self.last_error

        attempt_count = self.attempt_count

        state_version = self.state_version

        deadline: str | Unset = UNSET
        if not isinstance(self.deadline, Unset):
            deadline = self.deadline.isoformat()

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        requested_task_id = self.requested_task_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if remote_agent_id is not UNSET:
            field_dict["remote_agent_id"] = remote_agent_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if tool_call_id is not UNSET:
            field_dict["tool_call_id"] = tool_call_id
        if message_id is not UNSET:
            field_dict["message_id"] = message_id
        if requested_context_id is not UNSET:
            field_dict["requested_context_id"] = requested_context_id
        if remote_task_id is not UNSET:
            field_dict["remote_task_id"] = remote_task_id
        if remote_context_id is not UNSET:
            field_dict["remote_context_id"] = remote_context_id
        if status is not UNSET:
            field_dict["status"] = status
        if response_json is not UNSET:
            field_dict["response_json"] = response_json
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if attempt_count is not UNSET:
            field_dict["attempt_count"] = attempt_count
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if requested_task_id is not UNSET:
            field_dict["requested_task_id"] = requested_task_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        remote_agent_id = d.pop("remote_agent_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        tool_call_id = d.pop("tool_call_id", UNSET)

        message_id = d.pop("message_id", UNSET)

        requested_context_id = d.pop("requested_context_id", UNSET)

        remote_task_id = d.pop("remote_task_id", UNSET)

        remote_context_id = d.pop("remote_context_id", UNSET)

        status = d.pop("status", UNSET)

        response_json = d.pop("response_json", UNSET)

        last_error = d.pop("last_error", UNSET)

        attempt_count = d.pop("attempt_count", UNSET)

        state_version = d.pop("state_version", UNSET)

        _deadline = d.pop("deadline", UNSET)
        deadline: datetime.datetime | Unset
        if isinstance(_deadline, Unset):
            deadline = UNSET
        else:
            deadline = isoparse(_deadline)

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

        requested_task_id = d.pop("requested_task_id", UNSET)

        remote_a2a_invocation = cls(
            id=id,
            tenant_id=tenant_id,
            remote_agent_id=remote_agent_id,
            task_id=task_id,
            run_id=run_id,
            tool_call_id=tool_call_id,
            message_id=message_id,
            requested_context_id=requested_context_id,
            remote_task_id=remote_task_id,
            remote_context_id=remote_context_id,
            status=status,
            response_json=response_json,
            last_error=last_error,
            attempt_count=attempt_count,
            state_version=state_version,
            deadline=deadline,
            completed_at=completed_at,
            created_at=created_at,
            updated_at=updated_at,
            requested_task_id=requested_task_id,
        )

        remote_a2a_invocation.additional_properties = d
        return remote_a2a_invocation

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
