from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_input_request_response_schema import RunInputRequestResponseSchema


T = TypeVar("T", bound="RunInputRequest")


@_attrs_define
class RunInputRequest:
    """
    Attributes:
        id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        scope_task_id (str | Unset):
        message (str | Unset):
        response_schema (RunInputRequestResponseSchema | Unset):
        status (str | Unset):
        state_version (str | Unset):
        response (Any | Unset): Represents a dynamically typed value which can be either null, a number, a string, a
            boolean, a recursive struct value, or a list of values.
        response_artifact_ids (list[str] | Unset):
        requested_by (str | Unset):
        responded_by (str | Unset):
        expires_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        responded_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    scope_task_id: str | Unset = UNSET
    message: str | Unset = UNSET
    response_schema: RunInputRequestResponseSchema | Unset = UNSET
    status: str | Unset = UNSET
    state_version: str | Unset = UNSET
    response: Any | Unset = UNSET
    response_artifact_ids: list[str] | Unset = UNSET
    requested_by: str | Unset = UNSET
    responded_by: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    responded_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        task_id = self.task_id

        run_id = self.run_id

        scope_task_id = self.scope_task_id

        message = self.message

        response_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response_schema, Unset):
            response_schema = self.response_schema.to_dict()

        status = self.status

        state_version = self.state_version

        response = self.response

        response_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.response_artifact_ids, Unset):
            response_artifact_ids = self.response_artifact_ids

        requested_by = self.requested_by

        responded_by = self.responded_by

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        responded_at: str | Unset = UNSET
        if not isinstance(self.responded_at, Unset):
            responded_at = self.responded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if scope_task_id is not UNSET:
            field_dict["scope_task_id"] = scope_task_id
        if message is not UNSET:
            field_dict["message"] = message
        if response_schema is not UNSET:
            field_dict["response_schema"] = response_schema
        if status is not UNSET:
            field_dict["status"] = status
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if response is not UNSET:
            field_dict["response"] = response
        if response_artifact_ids is not UNSET:
            field_dict["response_artifact_ids"] = response_artifact_ids
        if requested_by is not UNSET:
            field_dict["requested_by"] = requested_by
        if responded_by is not UNSET:
            field_dict["responded_by"] = responded_by
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if responded_at is not UNSET:
            field_dict["responded_at"] = responded_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_input_request_response_schema import (
            RunInputRequestResponseSchema,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        scope_task_id = d.pop("scope_task_id", UNSET)

        message = d.pop("message", UNSET)

        _response_schema = d.pop("response_schema", UNSET)
        response_schema: RunInputRequestResponseSchema | Unset
        if isinstance(_response_schema, Unset):
            response_schema = UNSET
        else:
            response_schema = RunInputRequestResponseSchema.from_dict(_response_schema)

        status = d.pop("status", UNSET)

        state_version = d.pop("state_version", UNSET)

        response = d.pop("response", UNSET)

        response_artifact_ids = cast(list[str], d.pop("response_artifact_ids", UNSET))

        requested_by = d.pop("requested_by", UNSET)

        responded_by = d.pop("responded_by", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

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

        _responded_at = d.pop("responded_at", UNSET)
        responded_at: datetime.datetime | Unset
        if isinstance(_responded_at, Unset):
            responded_at = UNSET
        else:
            responded_at = isoparse(_responded_at)

        run_input_request = cls(
            id=id,
            task_id=task_id,
            run_id=run_id,
            scope_task_id=scope_task_id,
            message=message,
            response_schema=response_schema,
            status=status,
            state_version=state_version,
            response=response,
            response_artifact_ids=response_artifact_ids,
            requested_by=requested_by,
            responded_by=responded_by,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
            responded_at=responded_at,
        )

        run_input_request.additional_properties = d
        return run_input_request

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
