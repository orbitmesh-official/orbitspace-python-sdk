from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_billing_policy import RuntimeBillingPolicy


T = TypeVar("T", bound="RuntimeChargeSegment")


@_attrs_define
class RuntimeChargeSegment:
    """
    Attributes:
        id (str | Unset):
        run_id (str | Unset):
        task_id (str | Unset):
        resource_id (str | Unset):
        resource_kind (str | Unset):
        resource_name (str | Unset):
        quote (RuntimeBillingPolicy | Unset):
        cpu_millis (str | Unset):
        memory_bytes (str | Unset):
        gpu_milliunits (str | Unset):
        started_at (datetime.datetime | Unset):
        lease_expires_at (datetime.datetime | Unset):
        ended_at (datetime.datetime | Unset):
        duration_ms (str | Unset):
        status (str | Unset):
        currency (str | Unset):
        amount_microunits (str | Unset):
        posted (bool | Unset): Closed intervals are posted once. Open intervals are capped lease estimates.
    """

    id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_kind: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    quote: RuntimeBillingPolicy | Unset = UNSET
    cpu_millis: str | Unset = UNSET
    memory_bytes: str | Unset = UNSET
    gpu_milliunits: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    lease_expires_at: datetime.datetime | Unset = UNSET
    ended_at: datetime.datetime | Unset = UNSET
    duration_ms: str | Unset = UNSET
    status: str | Unset = UNSET
    currency: str | Unset = UNSET
    amount_microunits: str | Unset = UNSET
    posted: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        run_id = self.run_id

        task_id = self.task_id

        resource_id = self.resource_id

        resource_kind = self.resource_kind

        resource_name = self.resource_name

        quote: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quote, Unset):
            quote = self.quote.to_dict()

        cpu_millis = self.cpu_millis

        memory_bytes = self.memory_bytes

        gpu_milliunits = self.gpu_milliunits

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        lease_expires_at: str | Unset = UNSET
        if not isinstance(self.lease_expires_at, Unset):
            lease_expires_at = self.lease_expires_at.isoformat()

        ended_at: str | Unset = UNSET
        if not isinstance(self.ended_at, Unset):
            ended_at = self.ended_at.isoformat()

        duration_ms = self.duration_ms

        status = self.status

        currency = self.currency

        amount_microunits = self.amount_microunits

        posted = self.posted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_kind is not UNSET:
            field_dict["resource_kind"] = resource_kind
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if quote is not UNSET:
            field_dict["quote"] = quote
        if cpu_millis is not UNSET:
            field_dict["cpu_millis"] = cpu_millis
        if memory_bytes is not UNSET:
            field_dict["memory_bytes"] = memory_bytes
        if gpu_milliunits is not UNSET:
            field_dict["gpu_milliunits"] = gpu_milliunits
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if lease_expires_at is not UNSET:
            field_dict["lease_expires_at"] = lease_expires_at
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if status is not UNSET:
            field_dict["status"] = status
        if currency is not UNSET:
            field_dict["currency"] = currency
        if amount_microunits is not UNSET:
            field_dict["amount_microunits"] = amount_microunits
        if posted is not UNSET:
            field_dict["posted"] = posted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_billing_policy import RuntimeBillingPolicy

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        run_id = d.pop("run_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        resource_kind = d.pop("resource_kind", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        _quote = d.pop("quote", UNSET)
        quote: RuntimeBillingPolicy | Unset
        if isinstance(_quote, Unset):
            quote = UNSET
        else:
            quote = RuntimeBillingPolicy.from_dict(_quote)

        cpu_millis = d.pop("cpu_millis", UNSET)

        memory_bytes = d.pop("memory_bytes", UNSET)

        gpu_milliunits = d.pop("gpu_milliunits", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)

        _lease_expires_at = d.pop("lease_expires_at", UNSET)
        lease_expires_at: datetime.datetime | Unset
        if isinstance(_lease_expires_at, Unset):
            lease_expires_at = UNSET
        else:
            lease_expires_at = isoparse(_lease_expires_at)

        _ended_at = d.pop("ended_at", UNSET)
        ended_at: datetime.datetime | Unset
        if isinstance(_ended_at, Unset):
            ended_at = UNSET
        else:
            ended_at = isoparse(_ended_at)

        duration_ms = d.pop("duration_ms", UNSET)

        status = d.pop("status", UNSET)

        currency = d.pop("currency", UNSET)

        amount_microunits = d.pop("amount_microunits", UNSET)

        posted = d.pop("posted", UNSET)

        runtime_charge_segment = cls(
            id=id,
            run_id=run_id,
            task_id=task_id,
            resource_id=resource_id,
            resource_kind=resource_kind,
            resource_name=resource_name,
            quote=quote,
            cpu_millis=cpu_millis,
            memory_bytes=memory_bytes,
            gpu_milliunits=gpu_milliunits,
            started_at=started_at,
            lease_expires_at=lease_expires_at,
            ended_at=ended_at,
            duration_ms=duration_ms,
            status=status,
            currency=currency,
            amount_microunits=amount_microunits,
            posted=posted,
        )

        runtime_charge_segment.additional_properties = d
        return runtime_charge_segment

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
