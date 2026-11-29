from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invocation_usage import InvocationUsage


T = TypeVar("T", bound="ClientApplicationMetrics")


@_attrs_define
class ClientApplicationMetrics:
    """
    Attributes:
        integration_client_id (str | Unset):
        request_count (str | Unset):
        completed_count (str | Unset):
        error_count (str | Unset):
        cancelled_count (str | Unset):
        active_count (str | Unset):
        latency_sample_count (str | Unset):
        average_latency_ms (str | Unset):
        p50_latency_ms (str | Unset):
        p95_latency_ms (str | Unset):
        p99_latency_ms (str | Unset):
        usage (InvocationUsage | Unset):
    """

    integration_client_id: str | Unset = UNSET
    request_count: str | Unset = UNSET
    completed_count: str | Unset = UNSET
    error_count: str | Unset = UNSET
    cancelled_count: str | Unset = UNSET
    active_count: str | Unset = UNSET
    latency_sample_count: str | Unset = UNSET
    average_latency_ms: str | Unset = UNSET
    p50_latency_ms: str | Unset = UNSET
    p95_latency_ms: str | Unset = UNSET
    p99_latency_ms: str | Unset = UNSET
    usage: InvocationUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        integration_client_id = self.integration_client_id

        request_count = self.request_count

        completed_count = self.completed_count

        error_count = self.error_count

        cancelled_count = self.cancelled_count

        active_count = self.active_count

        latency_sample_count = self.latency_sample_count

        average_latency_ms = self.average_latency_ms

        p50_latency_ms = self.p50_latency_ms

        p95_latency_ms = self.p95_latency_ms

        p99_latency_ms = self.p99_latency_ms

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if integration_client_id is not UNSET:
            field_dict["integration_client_id"] = integration_client_id
        if request_count is not UNSET:
            field_dict["request_count"] = request_count
        if completed_count is not UNSET:
            field_dict["completed_count"] = completed_count
        if error_count is not UNSET:
            field_dict["error_count"] = error_count
        if cancelled_count is not UNSET:
            field_dict["cancelled_count"] = cancelled_count
        if active_count is not UNSET:
            field_dict["active_count"] = active_count
        if latency_sample_count is not UNSET:
            field_dict["latency_sample_count"] = latency_sample_count
        if average_latency_ms is not UNSET:
            field_dict["average_latency_ms"] = average_latency_ms
        if p50_latency_ms is not UNSET:
            field_dict["p50_latency_ms"] = p50_latency_ms
        if p95_latency_ms is not UNSET:
            field_dict["p95_latency_ms"] = p95_latency_ms
        if p99_latency_ms is not UNSET:
            field_dict["p99_latency_ms"] = p99_latency_ms
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invocation_usage import InvocationUsage

        d = dict(src_dict)
        integration_client_id = d.pop("integration_client_id", UNSET)

        request_count = d.pop("request_count", UNSET)

        completed_count = d.pop("completed_count", UNSET)

        error_count = d.pop("error_count", UNSET)

        cancelled_count = d.pop("cancelled_count", UNSET)

        active_count = d.pop("active_count", UNSET)

        latency_sample_count = d.pop("latency_sample_count", UNSET)

        average_latency_ms = d.pop("average_latency_ms", UNSET)

        p50_latency_ms = d.pop("p50_latency_ms", UNSET)

        p95_latency_ms = d.pop("p95_latency_ms", UNSET)

        p99_latency_ms = d.pop("p99_latency_ms", UNSET)

        _usage = d.pop("usage", UNSET)
        usage: InvocationUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = InvocationUsage.from_dict(_usage)

        client_application_metrics = cls(
            integration_client_id=integration_client_id,
            request_count=request_count,
            completed_count=completed_count,
            error_count=error_count,
            cancelled_count=cancelled_count,
            active_count=active_count,
            latency_sample_count=latency_sample_count,
            average_latency_ms=average_latency_ms,
            p50_latency_ms=p50_latency_ms,
            p95_latency_ms=p95_latency_ms,
            p99_latency_ms=p99_latency_ms,
            usage=usage,
        )

        client_application_metrics.additional_properties = d
        return client_application_metrics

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
