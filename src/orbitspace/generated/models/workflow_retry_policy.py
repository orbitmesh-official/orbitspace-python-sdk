from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkflowRetryPolicy")


@_attrs_define
class WorkflowRetryPolicy:
    """
    Attributes:
        max_attempts (int | Unset):
        initial_backoff_seconds (int | Unset):
        max_backoff_seconds (int | Unset):
        retryable_failure_codes (list[str] | Unset):
    """

    max_attempts: int | Unset = UNSET
    initial_backoff_seconds: int | Unset = UNSET
    max_backoff_seconds: int | Unset = UNSET
    retryable_failure_codes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_attempts = self.max_attempts

        initial_backoff_seconds = self.initial_backoff_seconds

        max_backoff_seconds = self.max_backoff_seconds

        retryable_failure_codes: list[str] | Unset = UNSET
        if not isinstance(self.retryable_failure_codes, Unset):
            retryable_failure_codes = self.retryable_failure_codes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_attempts is not UNSET:
            field_dict["max_attempts"] = max_attempts
        if initial_backoff_seconds is not UNSET:
            field_dict["initial_backoff_seconds"] = initial_backoff_seconds
        if max_backoff_seconds is not UNSET:
            field_dict["max_backoff_seconds"] = max_backoff_seconds
        if retryable_failure_codes is not UNSET:
            field_dict["retryable_failure_codes"] = retryable_failure_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_attempts = d.pop("max_attempts", UNSET)

        initial_backoff_seconds = d.pop("initial_backoff_seconds", UNSET)

        max_backoff_seconds = d.pop("max_backoff_seconds", UNSET)

        retryable_failure_codes = cast(
            list[str], d.pop("retryable_failure_codes", UNSET)
        )

        workflow_retry_policy = cls(
            max_attempts=max_attempts,
            initial_backoff_seconds=initial_backoff_seconds,
            max_backoff_seconds=max_backoff_seconds,
            retryable_failure_codes=retryable_failure_codes,
        )

        workflow_retry_policy.additional_properties = d
        return workflow_retry_policy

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
