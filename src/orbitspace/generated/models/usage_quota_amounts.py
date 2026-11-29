from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageQuotaAmounts")


@_attrs_define
class UsageQuotaAmounts:
    """
    Attributes:
        total_tokens (str | Unset):
        model_cost_microunits (str | Unset):
        compute_ms (str | Unset):
        gpu_ms (str | Unset):
        storage_byte_seconds (str | Unset):
        artifact_egress_bytes (str | Unset):
        network_ingress_bytes (str | Unset):
        network_egress_bytes (str | Unset):
        relay_bytes (str | Unset):
    """

    total_tokens: str | Unset = UNSET
    model_cost_microunits: str | Unset = UNSET
    compute_ms: str | Unset = UNSET
    gpu_ms: str | Unset = UNSET
    storage_byte_seconds: str | Unset = UNSET
    artifact_egress_bytes: str | Unset = UNSET
    network_ingress_bytes: str | Unset = UNSET
    network_egress_bytes: str | Unset = UNSET
    relay_bytes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_tokens = self.total_tokens

        model_cost_microunits = self.model_cost_microunits

        compute_ms = self.compute_ms

        gpu_ms = self.gpu_ms

        storage_byte_seconds = self.storage_byte_seconds

        artifact_egress_bytes = self.artifact_egress_bytes

        network_ingress_bytes = self.network_ingress_bytes

        network_egress_bytes = self.network_egress_bytes

        relay_bytes = self.relay_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total_tokens is not UNSET:
            field_dict["total_tokens"] = total_tokens
        if model_cost_microunits is not UNSET:
            field_dict["model_cost_microunits"] = model_cost_microunits
        if compute_ms is not UNSET:
            field_dict["compute_ms"] = compute_ms
        if gpu_ms is not UNSET:
            field_dict["gpu_ms"] = gpu_ms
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_tokens = d.pop("total_tokens", UNSET)

        model_cost_microunits = d.pop("model_cost_microunits", UNSET)

        compute_ms = d.pop("compute_ms", UNSET)

        gpu_ms = d.pop("gpu_ms", UNSET)

        storage_byte_seconds = d.pop("storage_byte_seconds", UNSET)

        artifact_egress_bytes = d.pop("artifact_egress_bytes", UNSET)

        network_ingress_bytes = d.pop("network_ingress_bytes", UNSET)

        network_egress_bytes = d.pop("network_egress_bytes", UNSET)

        relay_bytes = d.pop("relay_bytes", UNSET)

        usage_quota_amounts = cls(
            total_tokens=total_tokens,
            model_cost_microunits=model_cost_microunits,
            compute_ms=compute_ms,
            gpu_ms=gpu_ms,
            storage_byte_seconds=storage_byte_seconds,
            artifact_egress_bytes=artifact_egress_bytes,
            network_ingress_bytes=network_ingress_bytes,
            network_egress_bytes=network_egress_bytes,
            relay_bytes=relay_bytes,
        )

        usage_quota_amounts.additional_properties = d
        return usage_quota_amounts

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
