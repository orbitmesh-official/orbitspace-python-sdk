from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewMemoryCandidateRequest")


@_attrs_define
class ReviewMemoryCandidateRequest:
    """
    Attributes:
        id (str | Unset):
        expected_state_version (str | Unset):
        approve (bool | Unset):
        consent_basis (str | Unset):
        reason (str | Unset):
        idempotency_key (str | Unset):
    """

    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    approve: bool | Unset = UNSET
    consent_basis: str | Unset = UNSET
    reason: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_state_version = self.expected_state_version

        approve = self.approve

        consent_basis = self.consent_basis

        reason = self.reason

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if approve is not UNSET:
            field_dict["approve"] = approve
        if consent_basis is not UNSET:
            field_dict["consent_basis"] = consent_basis
        if reason is not UNSET:
            field_dict["reason"] = reason
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        approve = d.pop("approve", UNSET)

        consent_basis = d.pop("consent_basis", UNSET)

        reason = d.pop("reason", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        review_memory_candidate_request = cls(
            id=id,
            expected_state_version=expected_state_version,
            approve=approve,
            consent_basis=consent_basis,
            reason=reason,
            idempotency_key=idempotency_key,
        )

        review_memory_candidate_request.additional_properties = d
        return review_memory_candidate_request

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
