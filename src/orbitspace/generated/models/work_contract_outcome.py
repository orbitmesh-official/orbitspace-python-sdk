from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_evidence_check import WorkEvidenceCheck


T = TypeVar("T", bound="WorkContractOutcome")


@_attrs_define
class WorkContractOutcome:
    """
    Attributes:
        status (str | Unset):
        checks (list[WorkEvidenceCheck] | Unset):
        reason (str | Unset):
        evaluated_at (datetime.datetime | Unset):
    """

    status: str | Unset = UNSET
    checks: list[WorkEvidenceCheck] | Unset = UNSET
    reason: str | Unset = UNSET
    evaluated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        checks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)

        reason = self.reason

        evaluated_at: str | Unset = UNSET
        if not isinstance(self.evaluated_at, Unset):
            evaluated_at = self.evaluated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if checks is not UNSET:
            field_dict["checks"] = checks
        if reason is not UNSET:
            field_dict["reason"] = reason
        if evaluated_at is not UNSET:
            field_dict["evaluated_at"] = evaluated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_evidence_check import WorkEvidenceCheck

        d = dict(src_dict)
        status = d.pop("status", UNSET)

        _checks = d.pop("checks", UNSET)
        checks: list[WorkEvidenceCheck] | Unset = UNSET
        if _checks is not UNSET:
            checks = []
            for checks_item_data in _checks:
                checks_item = WorkEvidenceCheck.from_dict(checks_item_data)

                checks.append(checks_item)

        reason = d.pop("reason", UNSET)

        _evaluated_at = d.pop("evaluated_at", UNSET)
        evaluated_at: datetime.datetime | Unset
        if isinstance(_evaluated_at, Unset):
            evaluated_at = UNSET
        else:
            evaluated_at = isoparse(_evaluated_at)

        work_contract_outcome = cls(
            status=status,
            checks=checks,
            reason=reason,
            evaluated_at=evaluated_at,
        )

        work_contract_outcome.additional_properties = d
        return work_contract_outcome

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
