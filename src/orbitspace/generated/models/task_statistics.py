from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskStatistics")


@_attrs_define
class TaskStatistics:
    """
    Attributes:
        input_tokens (str | Unset):
        output_tokens (str | Unset):
        model_cost_microunits (str | Unset):
        compute_ms (str | Unset):
        gpu_ms (str | Unset):
        attempt_count (str | Unset):
        elapsed_ms (str | Unset): End-to-end wall time from the first Run start through completion or now.
        run_time_ms (str | Unset): Sum of active wall time across Run attempts.
        started_at (datetime.datetime | Unset):
        finished_at (datetime.datetime | Unset):
        cache_read_input_tokens (str | Unset):
        cache_write_input_tokens (str | Unset):
        cache_usage_reported (bool | Unset): False means the Provider did not return a cache-usage breakdown. This is
             different from a reported zero cache hit/write count.
        cache_read_reported (bool | Unset):
        cache_write_reported (bool | Unset):
    """

    input_tokens: str | Unset = UNSET
    output_tokens: str | Unset = UNSET
    model_cost_microunits: str | Unset = UNSET
    compute_ms: str | Unset = UNSET
    gpu_ms: str | Unset = UNSET
    attempt_count: str | Unset = UNSET
    elapsed_ms: str | Unset = UNSET
    run_time_ms: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    cache_read_input_tokens: str | Unset = UNSET
    cache_write_input_tokens: str | Unset = UNSET
    cache_usage_reported: bool | Unset = UNSET
    cache_read_reported: bool | Unset = UNSET
    cache_write_reported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        model_cost_microunits = self.model_cost_microunits

        compute_ms = self.compute_ms

        gpu_ms = self.gpu_ms

        attempt_count = self.attempt_count

        elapsed_ms = self.elapsed_ms

        run_time_ms = self.run_time_ms

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        cache_read_input_tokens = self.cache_read_input_tokens

        cache_write_input_tokens = self.cache_write_input_tokens

        cache_usage_reported = self.cache_usage_reported

        cache_read_reported = self.cache_read_reported

        cache_write_reported = self.cache_write_reported

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["output_tokens"] = output_tokens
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
        if run_time_ms is not UNSET:
            field_dict["run_time_ms"] = run_time_ms
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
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
        d = dict(src_dict)
        input_tokens = d.pop("input_tokens", UNSET)

        output_tokens = d.pop("output_tokens", UNSET)

        model_cost_microunits = d.pop("model_cost_microunits", UNSET)

        compute_ms = d.pop("compute_ms", UNSET)

        gpu_ms = d.pop("gpu_ms", UNSET)

        attempt_count = d.pop("attempt_count", UNSET)

        elapsed_ms = d.pop("elapsed_ms", UNSET)

        run_time_ms = d.pop("run_time_ms", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)

        _finished_at = d.pop("finished_at", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = isoparse(_finished_at)

        cache_read_input_tokens = d.pop("cache_read_input_tokens", UNSET)

        cache_write_input_tokens = d.pop("cache_write_input_tokens", UNSET)

        cache_usage_reported = d.pop("cache_usage_reported", UNSET)

        cache_read_reported = d.pop("cache_read_reported", UNSET)

        cache_write_reported = d.pop("cache_write_reported", UNSET)

        task_statistics = cls(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            model_cost_microunits=model_cost_microunits,
            compute_ms=compute_ms,
            gpu_ms=gpu_ms,
            attempt_count=attempt_count,
            elapsed_ms=elapsed_ms,
            run_time_ms=run_time_ms,
            started_at=started_at,
            finished_at=finished_at,
            cache_read_input_tokens=cache_read_input_tokens,
            cache_write_input_tokens=cache_write_input_tokens,
            cache_usage_reported=cache_usage_reported,
            cache_read_reported=cache_read_reported,
            cache_write_reported=cache_write_reported,
        )

        task_statistics.additional_properties = d
        return task_statistics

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
