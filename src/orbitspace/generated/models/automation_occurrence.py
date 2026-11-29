from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationOccurrence")


@_attrs_define
class AutomationOccurrence:
    """
    Attributes:
        result_delivery_json (str | Unset): Public delivery summary; excludes credentials, claims and result payload.
        execution_json (str | Unset): Public execution/resource association; excludes input, credentials and claims.
        id (str | Unset):
        automation_id (str | Unset):
        automation_version_id (str | Unset):
        event_id (str | Unset):
        status (str | Unset): queued/admitted/blocked describes trigger admission, not Task completion.
        invocation_id (str | Unset):
        attempts (int | Unset):
        error_code (str | Unset):
        available_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
    """

    result_delivery_json: str | Unset = UNSET
    execution_json: str | Unset = UNSET
    id: str | Unset = UNSET
    automation_id: str | Unset = UNSET
    automation_version_id: str | Unset = UNSET
    event_id: str | Unset = UNSET
    status: str | Unset = UNSET
    invocation_id: str | Unset = UNSET
    attempts: int | Unset = UNSET
    error_code: str | Unset = UNSET
    available_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result_delivery_json = self.result_delivery_json

        execution_json = self.execution_json

        id = self.id

        automation_id = self.automation_id

        automation_version_id = self.automation_version_id

        event_id = self.event_id

        status = self.status

        invocation_id = self.invocation_id

        attempts = self.attempts

        error_code = self.error_code

        available_at: str | Unset = UNSET
        if not isinstance(self.available_at, Unset):
            available_at = self.available_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if result_delivery_json is not UNSET:
            field_dict["result_delivery_json"] = result_delivery_json
        if execution_json is not UNSET:
            field_dict["execution_json"] = execution_json
        if id is not UNSET:
            field_dict["id"] = id
        if automation_id is not UNSET:
            field_dict["automation_id"] = automation_id
        if automation_version_id is not UNSET:
            field_dict["automation_version_id"] = automation_version_id
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if status is not UNSET:
            field_dict["status"] = status
        if invocation_id is not UNSET:
            field_dict["invocation_id"] = invocation_id
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if available_at is not UNSET:
            field_dict["available_at"] = available_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        result_delivery_json = d.pop("result_delivery_json", UNSET)

        execution_json = d.pop("execution_json", UNSET)

        id = d.pop("id", UNSET)

        automation_id = d.pop("automation_id", UNSET)

        automation_version_id = d.pop("automation_version_id", UNSET)

        event_id = d.pop("event_id", UNSET)

        status = d.pop("status", UNSET)

        invocation_id = d.pop("invocation_id", UNSET)

        attempts = d.pop("attempts", UNSET)

        error_code = d.pop("error_code", UNSET)

        _available_at = d.pop("available_at", UNSET)
        available_at: datetime.datetime | Unset
        if isinstance(_available_at, Unset):
            available_at = UNSET
        else:
            available_at = isoparse(_available_at)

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

        automation_occurrence = cls(
            result_delivery_json=result_delivery_json,
            execution_json=execution_json,
            id=id,
            automation_id=automation_id,
            automation_version_id=automation_version_id,
            event_id=event_id,
            status=status,
            invocation_id=invocation_id,
            attempts=attempts,
            error_code=error_code,
            available_at=available_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        automation_occurrence.additional_properties = d
        return automation_occurrence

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
