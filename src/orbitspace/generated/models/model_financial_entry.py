from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelFinancialEntry")


@_attrs_define
class ModelFinancialEntry:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        run_id (str | Unset):
        task_id (str | Unset):
        workspace_id (str | Unset):
        usage_ledger_entry_id (str | Unset):
        model_allocation_id (str | Unset):
        price_book_id (str | Unset):
        price_version_id (str | Unset):
        purpose (str | Unset):
        currency (str | Unset):
        status (str | Unset):
        reason (str | Unset):
        amount_microunits_total (str | Unset):
        posted_microunits_total (str | Unset):
        delta_microunits (str | Unset): Negative values are explicit credits; older debits remain unchanged.
        usage_sequence (str | Unset):
        model_route_digest (str | Unset):
        source_event_digest (str | Unset):
        observed_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    usage_ledger_entry_id: str | Unset = UNSET
    model_allocation_id: str | Unset = UNSET
    price_book_id: str | Unset = UNSET
    price_version_id: str | Unset = UNSET
    purpose: str | Unset = UNSET
    currency: str | Unset = UNSET
    status: str | Unset = UNSET
    reason: str | Unset = UNSET
    amount_microunits_total: str | Unset = UNSET
    posted_microunits_total: str | Unset = UNSET
    delta_microunits: str | Unset = UNSET
    usage_sequence: str | Unset = UNSET
    model_route_digest: str | Unset = UNSET
    source_event_digest: str | Unset = UNSET
    observed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        run_id = self.run_id

        task_id = self.task_id

        workspace_id = self.workspace_id

        usage_ledger_entry_id = self.usage_ledger_entry_id

        model_allocation_id = self.model_allocation_id

        price_book_id = self.price_book_id

        price_version_id = self.price_version_id

        purpose = self.purpose

        currency = self.currency

        status = self.status

        reason = self.reason

        amount_microunits_total = self.amount_microunits_total

        posted_microunits_total = self.posted_microunits_total

        delta_microunits = self.delta_microunits

        usage_sequence = self.usage_sequence

        model_route_digest = self.model_route_digest

        source_event_digest = self.source_event_digest

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if usage_ledger_entry_id is not UNSET:
            field_dict["usage_ledger_entry_id"] = usage_ledger_entry_id
        if model_allocation_id is not UNSET:
            field_dict["model_allocation_id"] = model_allocation_id
        if price_book_id is not UNSET:
            field_dict["price_book_id"] = price_book_id
        if price_version_id is not UNSET:
            field_dict["price_version_id"] = price_version_id
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if amount_microunits_total is not UNSET:
            field_dict["amount_microunits_total"] = amount_microunits_total
        if posted_microunits_total is not UNSET:
            field_dict["posted_microunits_total"] = posted_microunits_total
        if delta_microunits is not UNSET:
            field_dict["delta_microunits"] = delta_microunits
        if usage_sequence is not UNSET:
            field_dict["usage_sequence"] = usage_sequence
        if model_route_digest is not UNSET:
            field_dict["model_route_digest"] = model_route_digest
        if source_event_digest is not UNSET:
            field_dict["source_event_digest"] = source_event_digest
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        usage_ledger_entry_id = d.pop("usage_ledger_entry_id", UNSET)

        model_allocation_id = d.pop("model_allocation_id", UNSET)

        price_book_id = d.pop("price_book_id", UNSET)

        price_version_id = d.pop("price_version_id", UNSET)

        purpose = d.pop("purpose", UNSET)

        currency = d.pop("currency", UNSET)

        status = d.pop("status", UNSET)

        reason = d.pop("reason", UNSET)

        amount_microunits_total = d.pop("amount_microunits_total", UNSET)

        posted_microunits_total = d.pop("posted_microunits_total", UNSET)

        delta_microunits = d.pop("delta_microunits", UNSET)

        usage_sequence = d.pop("usage_sequence", UNSET)

        model_route_digest = d.pop("model_route_digest", UNSET)

        source_event_digest = d.pop("source_event_digest", UNSET)

        _observed_at = d.pop("observed_at", UNSET)
        observed_at: datetime.datetime | Unset
        if isinstance(_observed_at, Unset):
            observed_at = UNSET
        else:
            observed_at = isoparse(_observed_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        model_financial_entry = cls(
            id=id,
            tenant_id=tenant_id,
            run_id=run_id,
            task_id=task_id,
            workspace_id=workspace_id,
            usage_ledger_entry_id=usage_ledger_entry_id,
            model_allocation_id=model_allocation_id,
            price_book_id=price_book_id,
            price_version_id=price_version_id,
            purpose=purpose,
            currency=currency,
            status=status,
            reason=reason,
            amount_microunits_total=amount_microunits_total,
            posted_microunits_total=posted_microunits_total,
            delta_microunits=delta_microunits,
            usage_sequence=usage_sequence,
            model_route_digest=model_route_digest,
            source_event_digest=source_event_digest,
            observed_at=observed_at,
            created_at=created_at,
        )

        model_financial_entry.additional_properties = d
        return model_financial_entry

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
