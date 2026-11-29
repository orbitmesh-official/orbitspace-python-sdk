from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_cost_total import UsageCostTotal


T = TypeVar("T", bound="UsageSummary")


@_attrs_define
class UsageSummary:
    """
    Attributes:
        tenant_id (str | Unset):
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        entry_count (str | Unset):
        input_tokens (str | Unset):
        output_tokens (str | Unset):
        compute_ms (str | Unset):
        gpu_ms (str | Unset):
        model_costs_by_currency (list[UsageCostTotal] | Unset):
        storage_byte_seconds (str | Unset):
        artifact_egress_bytes (str | Unset):
        network_ingress_bytes (str | Unset):
        network_egress_bytes (str | Unset):
        relay_bytes (str | Unset):
        cache_read_input_tokens (str | Unset):
        cache_write_input_tokens (str | Unset):
        cache_usage_reported (bool | Unset):
        cache_read_reported (bool | Unset):
        cache_write_reported (bool | Unset):
    """

    tenant_id: str | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    entry_count: str | Unset = UNSET
    input_tokens: str | Unset = UNSET
    output_tokens: str | Unset = UNSET
    compute_ms: str | Unset = UNSET
    gpu_ms: str | Unset = UNSET
    model_costs_by_currency: list[UsageCostTotal] | Unset = UNSET
    storage_byte_seconds: str | Unset = UNSET
    artifact_egress_bytes: str | Unset = UNSET
    network_ingress_bytes: str | Unset = UNSET
    network_egress_bytes: str | Unset = UNSET
    relay_bytes: str | Unset = UNSET
    cache_read_input_tokens: str | Unset = UNSET
    cache_write_input_tokens: str | Unset = UNSET
    cache_usage_reported: bool | Unset = UNSET
    cache_read_reported: bool | Unset = UNSET
    cache_write_reported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        entry_count = self.entry_count

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        compute_ms = self.compute_ms

        gpu_ms = self.gpu_ms

        model_costs_by_currency: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.model_costs_by_currency, Unset):
            model_costs_by_currency = []
            for model_costs_by_currency_item_data in self.model_costs_by_currency:
                model_costs_by_currency_item = (
                    model_costs_by_currency_item_data.to_dict()
                )
                model_costs_by_currency.append(model_costs_by_currency_item)

        storage_byte_seconds = self.storage_byte_seconds

        artifact_egress_bytes = self.artifact_egress_bytes

        network_ingress_bytes = self.network_ingress_bytes

        network_egress_bytes = self.network_egress_bytes

        relay_bytes = self.relay_bytes

        cache_read_input_tokens = self.cache_read_input_tokens

        cache_write_input_tokens = self.cache_write_input_tokens

        cache_usage_reported = self.cache_usage_reported

        cache_read_reported = self.cache_read_reported

        cache_write_reported = self.cache_write_reported

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if entry_count is not UNSET:
            field_dict["entry_count"] = entry_count
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["output_tokens"] = output_tokens
        if compute_ms is not UNSET:
            field_dict["compute_ms"] = compute_ms
        if gpu_ms is not UNSET:
            field_dict["gpu_ms"] = gpu_ms
        if model_costs_by_currency is not UNSET:
            field_dict["model_costs_by_currency"] = model_costs_by_currency
        if storage_byte_seconds is not UNSET:
            field_dict["storage_byte_seconds"] = storage_byte_seconds
        if artifact_egress_bytes is not UNSET:
            field_dict["artifact_egress_bytes"] = artifact_egress_bytes
        if network_ingress_bytes is not UNSET:
            field_dict["network_ingress_bytes"] = network_ingress_bytes
        if network_egress_bytes is not UNSET:
            field_dict["network_egress_bytes"] = network_egress_bytes
        if relay_bytes is not UNSET:
            field_dict["relay_bytes"] = relay_bytes
        if cache_read_input_tokens is not UNSET:
            field_dict["cache_read_input_tokens"] = cache_read_input_tokens
        if cache_write_input_tokens is not UNSET:
            field_dict["cache_write_input_tokens"] = cache_write_input_tokens
        if cache_usage_reported is not UNSET:
            field_dict["cache_usage_reported"] = cache_usage_reported
        if cache_read_reported is not UNSET:
            field_dict["cache_read_reported"] = cache_read_reported
        if cache_write_reported is not UNSET:
            field_dict["cache_write_reported"] = cache_write_reported

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_cost_total import UsageCostTotal

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id", UNSET)

        _start_time = d.pop("start_time", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = isoparse(_start_time)

        _end_time = d.pop("end_time", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time, Unset):
            end_time = UNSET
        else:
            end_time = isoparse(_end_time)

        entry_count = d.pop("entry_count", UNSET)

        input_tokens = d.pop("input_tokens", UNSET)

        output_tokens = d.pop("output_tokens", UNSET)

        compute_ms = d.pop("compute_ms", UNSET)

        gpu_ms = d.pop("gpu_ms", UNSET)

        _model_costs_by_currency = d.pop("model_costs_by_currency", UNSET)
        model_costs_by_currency: list[UsageCostTotal] | Unset = UNSET
        if _model_costs_by_currency is not UNSET:
            model_costs_by_currency = []
            for model_costs_by_currency_item_data in _model_costs_by_currency:
                model_costs_by_currency_item = UsageCostTotal.from_dict(
                    model_costs_by_currency_item_data
                )

                model_costs_by_currency.append(model_costs_by_currency_item)

        storage_byte_seconds = d.pop("storage_byte_seconds", UNSET)

        artifact_egress_bytes = d.pop("artifact_egress_bytes", UNSET)

        network_ingress_bytes = d.pop("network_ingress_bytes", UNSET)

        network_egress_bytes = d.pop("network_egress_bytes", UNSET)

        relay_bytes = d.pop("relay_bytes", UNSET)

        cache_read_input_tokens = d.pop("cache_read_input_tokens", UNSET)

        cache_write_input_tokens = d.pop("cache_write_input_tokens", UNSET)

        cache_usage_reported = d.pop("cache_usage_reported", UNSET)

        cache_read_reported = d.pop("cache_read_reported", UNSET)

        cache_write_reported = d.pop("cache_write_reported", UNSET)

        usage_summary = cls(
            tenant_id=tenant_id,
            start_time=start_time,
            end_time=end_time,
            entry_count=entry_count,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            compute_ms=compute_ms,
            gpu_ms=gpu_ms,
            model_costs_by_currency=model_costs_by_currency,
            storage_byte_seconds=storage_byte_seconds,
            artifact_egress_bytes=artifact_egress_bytes,
            network_ingress_bytes=network_ingress_bytes,
            network_egress_bytes=network_egress_bytes,
            relay_bytes=relay_bytes,
            cache_read_input_tokens=cache_read_input_tokens,
            cache_write_input_tokens=cache_write_input_tokens,
            cache_usage_reported=cache_usage_reported,
            cache_read_reported=cache_read_reported,
            cache_write_reported=cache_write_reported,
        )

        usage_summary.additional_properties = d
        return usage_summary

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
