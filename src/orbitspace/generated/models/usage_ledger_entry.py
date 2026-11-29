from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_ledger_entry_attributes import UsageLedgerEntryAttributes


T = TypeVar("T", bound="UsageLedgerEntry")


@_attrs_define
class UsageLedgerEntry:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        run_id (str | Unset):
        task_id (str | Unset):
        workspace_id (str | Unset):
        agent_version_id (str | Unset):
        reporter_identity_id (str | Unset):
        provider_registry_version_id (str | Unset):
        sequence (str | Unset):
        worker_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):
        model_route_digest (str | Unset):
        currency (str | Unset):
        input_tokens_delta (str | Unset):
        output_tokens_delta (str | Unset):
        model_cost_microunits_delta (str | Unset):
        compute_ms_delta (str | Unset):
        gpu_ms_delta (str | Unset):
        input_tokens_total (str | Unset):
        output_tokens_total (str | Unset):
        model_cost_microunits_total (str | Unset):
        compute_ms_total (str | Unset):
        gpu_ms_total (str | Unset):
        observed_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        source (str | Unset):
        source_event_id (str | Unset):
        resource_type (str | Unset):
        resource_id (str | Unset):
        metering_point (str | Unset):
        storage_byte_seconds_delta (str | Unset):
        artifact_egress_bytes_delta (str | Unset):
        network_ingress_bytes_delta (str | Unset):
        network_egress_bytes_delta (str | Unset):
        relay_bytes_delta (str | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        attributes (UsageLedgerEntryAttributes | Unset):
        cache_read_input_tokens_delta (str | Unset):
        cache_write_input_tokens_delta (str | Unset):
        cache_read_input_tokens_total (str | Unset):
        cache_write_input_tokens_total (str | Unset):
        cache_usage_reported (bool | Unset):
        cache_read_reported (bool | Unset):
        cache_write_reported (bool | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    reporter_identity_id: str | Unset = UNSET
    provider_registry_version_id: str | Unset = UNSET
    sequence: str | Unset = UNSET
    worker_id: str | Unset = UNSET
    provider: str | Unset = UNSET
    model: str | Unset = UNSET
    model_route_digest: str | Unset = UNSET
    currency: str | Unset = UNSET
    input_tokens_delta: str | Unset = UNSET
    output_tokens_delta: str | Unset = UNSET
    model_cost_microunits_delta: str | Unset = UNSET
    compute_ms_delta: str | Unset = UNSET
    gpu_ms_delta: str | Unset = UNSET
    input_tokens_total: str | Unset = UNSET
    output_tokens_total: str | Unset = UNSET
    model_cost_microunits_total: str | Unset = UNSET
    compute_ms_total: str | Unset = UNSET
    gpu_ms_total: str | Unset = UNSET
    observed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    source: str | Unset = UNSET
    source_event_id: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    metering_point: str | Unset = UNSET
    storage_byte_seconds_delta: str | Unset = UNSET
    artifact_egress_bytes_delta: str | Unset = UNSET
    network_ingress_bytes_delta: str | Unset = UNSET
    network_egress_bytes_delta: str | Unset = UNSET
    relay_bytes_delta: str | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    attributes: UsageLedgerEntryAttributes | Unset = UNSET
    cache_read_input_tokens_delta: str | Unset = UNSET
    cache_write_input_tokens_delta: str | Unset = UNSET
    cache_read_input_tokens_total: str | Unset = UNSET
    cache_write_input_tokens_total: str | Unset = UNSET
    cache_usage_reported: bool | Unset = UNSET
    cache_read_reported: bool | Unset = UNSET
    cache_write_reported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        run_id = self.run_id

        task_id = self.task_id

        workspace_id = self.workspace_id

        agent_version_id = self.agent_version_id

        reporter_identity_id = self.reporter_identity_id

        provider_registry_version_id = self.provider_registry_version_id

        sequence = self.sequence

        worker_id = self.worker_id

        provider = self.provider

        model = self.model

        model_route_digest = self.model_route_digest

        currency = self.currency

        input_tokens_delta = self.input_tokens_delta

        output_tokens_delta = self.output_tokens_delta

        model_cost_microunits_delta = self.model_cost_microunits_delta

        compute_ms_delta = self.compute_ms_delta

        gpu_ms_delta = self.gpu_ms_delta

        input_tokens_total = self.input_tokens_total

        output_tokens_total = self.output_tokens_total

        model_cost_microunits_total = self.model_cost_microunits_total

        compute_ms_total = self.compute_ms_total

        gpu_ms_total = self.gpu_ms_total

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        source = self.source

        source_event_id = self.source_event_id

        resource_type = self.resource_type

        resource_id = self.resource_id

        metering_point = self.metering_point

        storage_byte_seconds_delta = self.storage_byte_seconds_delta

        artifact_egress_bytes_delta = self.artifact_egress_bytes_delta

        network_ingress_bytes_delta = self.network_ingress_bytes_delta

        network_egress_bytes_delta = self.network_egress_bytes_delta

        relay_bytes_delta = self.relay_bytes_delta

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        cache_read_input_tokens_delta = self.cache_read_input_tokens_delta

        cache_write_input_tokens_delta = self.cache_write_input_tokens_delta

        cache_read_input_tokens_total = self.cache_read_input_tokens_total

        cache_write_input_tokens_total = self.cache_write_input_tokens_total

        cache_usage_reported = self.cache_usage_reported

        cache_read_reported = self.cache_read_reported

        cache_write_reported = self.cache_write_reported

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
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if reporter_identity_id is not UNSET:
            field_dict["reporter_identity_id"] = reporter_identity_id
        if provider_registry_version_id is not UNSET:
            field_dict["provider_registry_version_id"] = provider_registry_version_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if worker_id is not UNSET:
            field_dict["worker_id"] = worker_id
        if provider is not UNSET:
            field_dict["provider"] = provider
        if model is not UNSET:
            field_dict["model"] = model
        if model_route_digest is not UNSET:
            field_dict["model_route_digest"] = model_route_digest
        if currency is not UNSET:
            field_dict["currency"] = currency
        if input_tokens_delta is not UNSET:
            field_dict["input_tokens_delta"] = input_tokens_delta
        if output_tokens_delta is not UNSET:
            field_dict["output_tokens_delta"] = output_tokens_delta
        if model_cost_microunits_delta is not UNSET:
            field_dict["model_cost_microunits_delta"] = model_cost_microunits_delta
        if compute_ms_delta is not UNSET:
            field_dict["compute_ms_delta"] = compute_ms_delta
        if gpu_ms_delta is not UNSET:
            field_dict["gpu_ms_delta"] = gpu_ms_delta
        if input_tokens_total is not UNSET:
            field_dict["input_tokens_total"] = input_tokens_total
        if output_tokens_total is not UNSET:
            field_dict["output_tokens_total"] = output_tokens_total
        if model_cost_microunits_total is not UNSET:
            field_dict["model_cost_microunits_total"] = model_cost_microunits_total
        if compute_ms_total is not UNSET:
            field_dict["compute_ms_total"] = compute_ms_total
        if gpu_ms_total is not UNSET:
            field_dict["gpu_ms_total"] = gpu_ms_total
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if source is not UNSET:
            field_dict["source"] = source
        if source_event_id is not UNSET:
            field_dict["source_event_id"] = source_event_id
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if metering_point is not UNSET:
            field_dict["metering_point"] = metering_point
        if storage_byte_seconds_delta is not UNSET:
            field_dict["storage_byte_seconds_delta"] = storage_byte_seconds_delta
        if artifact_egress_bytes_delta is not UNSET:
            field_dict["artifact_egress_bytes_delta"] = artifact_egress_bytes_delta
        if network_ingress_bytes_delta is not UNSET:
            field_dict["network_ingress_bytes_delta"] = network_ingress_bytes_delta
        if network_egress_bytes_delta is not UNSET:
            field_dict["network_egress_bytes_delta"] = network_egress_bytes_delta
        if relay_bytes_delta is not UNSET:
            field_dict["relay_bytes_delta"] = relay_bytes_delta
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if cache_read_input_tokens_delta is not UNSET:
            field_dict["cache_read_input_tokens_delta"] = cache_read_input_tokens_delta
        if cache_write_input_tokens_delta is not UNSET:
            field_dict["cache_write_input_tokens_delta"] = (
                cache_write_input_tokens_delta
            )
        if cache_read_input_tokens_total is not UNSET:
            field_dict["cache_read_input_tokens_total"] = cache_read_input_tokens_total
        if cache_write_input_tokens_total is not UNSET:
            field_dict["cache_write_input_tokens_total"] = (
                cache_write_input_tokens_total
            )
        if cache_usage_reported is not UNSET:
            field_dict["cache_usage_reported"] = cache_usage_reported
        if cache_read_reported is not UNSET:
            field_dict["cache_read_reported"] = cache_read_reported
        if cache_write_reported is not UNSET:
            field_dict["cache_write_reported"] = cache_write_reported

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_ledger_entry_attributes import UsageLedgerEntryAttributes

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        reporter_identity_id = d.pop("reporter_identity_id", UNSET)

        provider_registry_version_id = d.pop("provider_registry_version_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        worker_id = d.pop("worker_id", UNSET)

        provider = d.pop("provider", UNSET)

        model = d.pop("model", UNSET)

        model_route_digest = d.pop("model_route_digest", UNSET)

        currency = d.pop("currency", UNSET)

        input_tokens_delta = d.pop("input_tokens_delta", UNSET)

        output_tokens_delta = d.pop("output_tokens_delta", UNSET)

        model_cost_microunits_delta = d.pop("model_cost_microunits_delta", UNSET)

        compute_ms_delta = d.pop("compute_ms_delta", UNSET)

        gpu_ms_delta = d.pop("gpu_ms_delta", UNSET)

        input_tokens_total = d.pop("input_tokens_total", UNSET)

        output_tokens_total = d.pop("output_tokens_total", UNSET)

        model_cost_microunits_total = d.pop("model_cost_microunits_total", UNSET)

        compute_ms_total = d.pop("compute_ms_total", UNSET)

        gpu_ms_total = d.pop("gpu_ms_total", UNSET)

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

        source = d.pop("source", UNSET)

        source_event_id = d.pop("source_event_id", UNSET)

        resource_type = d.pop("resource_type", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        metering_point = d.pop("metering_point", UNSET)

        storage_byte_seconds_delta = d.pop("storage_byte_seconds_delta", UNSET)

        artifact_egress_bytes_delta = d.pop("artifact_egress_bytes_delta", UNSET)

        network_ingress_bytes_delta = d.pop("network_ingress_bytes_delta", UNSET)

        network_egress_bytes_delta = d.pop("network_egress_bytes_delta", UNSET)

        relay_bytes_delta = d.pop("relay_bytes_delta", UNSET)

        _period_start = d.pop("period_start", UNSET)
        period_start: datetime.datetime | Unset
        if isinstance(_period_start, Unset):
            period_start = UNSET
        else:
            period_start = isoparse(_period_start)

        _period_end = d.pop("period_end", UNSET)
        period_end: datetime.datetime | Unset
        if isinstance(_period_end, Unset):
            period_end = UNSET
        else:
            period_end = isoparse(_period_end)

        _attributes = d.pop("attributes", UNSET)
        attributes: UsageLedgerEntryAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = UsageLedgerEntryAttributes.from_dict(_attributes)

        cache_read_input_tokens_delta = d.pop("cache_read_input_tokens_delta", UNSET)

        cache_write_input_tokens_delta = d.pop("cache_write_input_tokens_delta", UNSET)

        cache_read_input_tokens_total = d.pop("cache_read_input_tokens_total", UNSET)

        cache_write_input_tokens_total = d.pop("cache_write_input_tokens_total", UNSET)

        cache_usage_reported = d.pop("cache_usage_reported", UNSET)

        cache_read_reported = d.pop("cache_read_reported", UNSET)

        cache_write_reported = d.pop("cache_write_reported", UNSET)

        usage_ledger_entry = cls(
            id=id,
            tenant_id=tenant_id,
            run_id=run_id,
            task_id=task_id,
            workspace_id=workspace_id,
            agent_version_id=agent_version_id,
            reporter_identity_id=reporter_identity_id,
            provider_registry_version_id=provider_registry_version_id,
            sequence=sequence,
            worker_id=worker_id,
            provider=provider,
            model=model,
            model_route_digest=model_route_digest,
            currency=currency,
            input_tokens_delta=input_tokens_delta,
            output_tokens_delta=output_tokens_delta,
            model_cost_microunits_delta=model_cost_microunits_delta,
            compute_ms_delta=compute_ms_delta,
            gpu_ms_delta=gpu_ms_delta,
            input_tokens_total=input_tokens_total,
            output_tokens_total=output_tokens_total,
            model_cost_microunits_total=model_cost_microunits_total,
            compute_ms_total=compute_ms_total,
            gpu_ms_total=gpu_ms_total,
            observed_at=observed_at,
            created_at=created_at,
            source=source,
            source_event_id=source_event_id,
            resource_type=resource_type,
            resource_id=resource_id,
            metering_point=metering_point,
            storage_byte_seconds_delta=storage_byte_seconds_delta,
            artifact_egress_bytes_delta=artifact_egress_bytes_delta,
            network_ingress_bytes_delta=network_ingress_bytes_delta,
            network_egress_bytes_delta=network_egress_bytes_delta,
            relay_bytes_delta=relay_bytes_delta,
            period_start=period_start,
            period_end=period_end,
            attributes=attributes,
            cache_read_input_tokens_delta=cache_read_input_tokens_delta,
            cache_write_input_tokens_delta=cache_write_input_tokens_delta,
            cache_read_input_tokens_total=cache_read_input_tokens_total,
            cache_write_input_tokens_total=cache_write_input_tokens_total,
            cache_usage_reported=cache_usage_reported,
            cache_read_reported=cache_read_reported,
            cache_write_reported=cache_write_reported,
        )

        usage_ledger_entry.additional_properties = d
        return usage_ledger_entry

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
