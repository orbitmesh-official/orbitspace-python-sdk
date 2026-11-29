from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvocationUsage")


@_attrs_define
class InvocationUsage:
    """
    Attributes:
        input_tokens (str | Unset):
        output_tokens (str | Unset):
        cache_read_input_tokens (str | Unset):
        cache_write_input_tokens (str | Unset):
        cache_read_reported (bool | Unset):
        cache_write_reported (bool | Unset):
        model_cost_microunits (str | Unset):
        compute_ms (str | Unset):
        gpu_ms (str | Unset):
        attempt_count (str | Unset):
        elapsed_ms (str | Unset):
        input_artifact_count (str | Unset):
        input_artifact_bytes (str | Unset):
        output_artifact_count (str | Unset):
        output_artifact_bytes (str | Unset):
    """

    input_tokens: str | Unset = UNSET
    output_tokens: str | Unset = UNSET
    cache_read_input_tokens: str | Unset = UNSET
    cache_write_input_tokens: str | Unset = UNSET
    cache_read_reported: bool | Unset = UNSET
    cache_write_reported: bool | Unset = UNSET
    model_cost_microunits: str | Unset = UNSET
    compute_ms: str | Unset = UNSET
    gpu_ms: str | Unset = UNSET
    attempt_count: str | Unset = UNSET
    elapsed_ms: str | Unset = UNSET
    input_artifact_count: str | Unset = UNSET
    input_artifact_bytes: str | Unset = UNSET
    output_artifact_count: str | Unset = UNSET
    output_artifact_bytes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        cache_read_input_tokens = self.cache_read_input_tokens

        cache_write_input_tokens = self.cache_write_input_tokens

        cache_read_reported = self.cache_read_reported

        cache_write_reported = self.cache_write_reported

        model_cost_microunits = self.model_cost_microunits

        compute_ms = self.compute_ms

        gpu_ms = self.gpu_ms

        attempt_count = self.attempt_count

        elapsed_ms = self.elapsed_ms

        input_artifact_count = self.input_artifact_count

        input_artifact_bytes = self.input_artifact_bytes

        output_artifact_count = self.output_artifact_count

        output_artifact_bytes = self.output_artifact_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["output_tokens"] = output_tokens
        if cache_read_input_tokens is not UNSET:
            field_dict["cache_read_input_tokens"] = cache_read_input_tokens
        if cache_write_input_tokens is not UNSET:
            field_dict["cache_write_input_tokens"] = cache_write_input_tokens
        if cache_read_reported is not UNSET:
            field_dict["cache_read_reported"] = cache_read_reported
        if cache_write_reported is not UNSET:
            field_dict["cache_write_reported"] = cache_write_reported
        if model_cost_microunits is not UNSET:
            field_dict["model_cost_microunits"] = model_cost_microunits
        if compute_ms is not UNSET:
            field_dict["compute_ms"] = compute_ms
        if gpu_ms is not UNSET:
            field_dict["gpu_ms"] = gpu_ms
        if attempt_count is not UNSET:
            field_dict["attempt_count"] = attempt_count
        if elapsed_ms is not UNSET:
            field_dict["elapsed_ms"] = elapsed_ms
        if input_artifact_count is not UNSET:
            field_dict["input_artifact_count"] = input_artifact_count
        if input_artifact_bytes is not UNSET:
            field_dict["input_artifact_bytes"] = input_artifact_bytes
        if output_artifact_count is not UNSET:
            field_dict["output_artifact_count"] = output_artifact_count
        if output_artifact_bytes is not UNSET:
            field_dict["output_artifact_bytes"] = output_artifact_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        input_tokens = d.pop("input_tokens", UNSET)

        output_tokens = d.pop("output_tokens", UNSET)

        cache_read_input_tokens = d.pop("cache_read_input_tokens", UNSET)

        cache_write_input_tokens = d.pop("cache_write_input_tokens", UNSET)

        cache_read_reported = d.pop("cache_read_reported", UNSET)

        cache_write_reported = d.pop("cache_write_reported", UNSET)

        model_cost_microunits = d.pop("model_cost_microunits", UNSET)

        compute_ms = d.pop("compute_ms", UNSET)

        gpu_ms = d.pop("gpu_ms", UNSET)

        attempt_count = d.pop("attempt_count", UNSET)

        elapsed_ms = d.pop("elapsed_ms", UNSET)

        input_artifact_count = d.pop("input_artifact_count", UNSET)

        input_artifact_bytes = d.pop("input_artifact_bytes", UNSET)

        output_artifact_count = d.pop("output_artifact_count", UNSET)

        output_artifact_bytes = d.pop("output_artifact_bytes", UNSET)

        invocation_usage = cls(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cache_read_input_tokens=cache_read_input_tokens,
            cache_write_input_tokens=cache_write_input_tokens,
            cache_read_reported=cache_read_reported,
            cache_write_reported=cache_write_reported,
            model_cost_microunits=model_cost_microunits,
            compute_ms=compute_ms,
            gpu_ms=gpu_ms,
            attempt_count=attempt_count,
            elapsed_ms=elapsed_ms,
            input_artifact_count=input_artifact_count,
            input_artifact_bytes=input_artifact_bytes,
            output_artifact_count=output_artifact_count,
            output_artifact_bytes=output_artifact_bytes,
        )

        invocation_usage.additional_properties = d
        return invocation_usage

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
