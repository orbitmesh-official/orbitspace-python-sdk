from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReplyTaskInputRequestRequest")


@_attrs_define
class ReplyTaskInputRequestRequest:
    """
    Attributes:
        id (str | Unset):
        expected_state_version (str | Unset):
        response (Any | Unset): Represents a dynamically typed value which can be either null, a number, a string, a
            boolean, a recursive struct value, or a list of values.
        artifact_ids (list[str] | Unset):
        idempotency_key (str | Unset):
    """

    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    response: Any | Unset = UNSET
    artifact_ids: list[str] | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_state_version = self.expected_state_version

        response = self.response

        artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.artifact_ids, Unset):
            artifact_ids = self.artifact_ids

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if response is not UNSET:
            field_dict["response"] = response
        if artifact_ids is not UNSET:
            field_dict["artifact_ids"] = artifact_ids
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        response = d.pop("response", UNSET)

        artifact_ids = cast(list[str], d.pop("artifact_ids", UNSET))

        idempotency_key = d.pop("idempotency_key", UNSET)

        reply_task_input_request_request = cls(
            id=id,
            expected_state_version=expected_state_version,
            response=response,
            artifact_ids=artifact_ids,
            idempotency_key=idempotency_key,
        )

        reply_task_input_request_request.additional_properties = d
        return reply_task_input_request_request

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
