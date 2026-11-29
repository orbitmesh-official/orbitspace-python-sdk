from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_context_compaction_attempt import ModelContextCompactionAttempt
    from ..models.model_context_composition import ModelContextComposition
    from ..models.model_context_retention import ModelContextRetention


T = TypeVar("T", bound="ModelContextProgress")


@_attrs_define
class ModelContextProgress:
    """Last request measurements and compaction provenance; zero without the reporting
    flag means unknown. Cumulative consumption remains in TaskStatistics.

       Attributes:
           last_event_sequence (str | Unset):
           session_id (str | Unset):
           model (str | Unset):
           context_window_tokens (str | Unset):
           max_output_tokens (str | Unset):
           output_reserve_tokens (str | Unset):
           input_limit_tokens (str | Unset):
           input_tokens (str | Unset):
           tokens_reported (bool | Unset):
           request_bytes (str | Unset):
           bytes_reported (bool | Unset):
           trigger_bytes (str | Unset):
           limits_source (str | Unset):
           usage_source (str | Unset):
           compaction_count (str | Unset):
           compaction_state (str | Unset):
           last_compaction_id (str | Unset):
           before_bytes (str | Unset):
           after_bytes (str | Unset):
           source_digest (str | Unset):
           composition (ModelContextComposition | Unset): Measured serialized request categories. These byte counts are not
               token
                estimates and media nodes are not mixed into the text categories.
           retention (ModelContextRetention | Unset): Most recent bounded retention decision used by the context engine.
           compaction_skip_reason (str | Unset):
           compaction_attempt_count (str | Unset):
           constraint_count (str | Unset):
           overflow_recovery_count (str | Unset):
           latest_compaction_attempt (ModelContextCompactionAttempt | Unset): Latest durable compaction attempt, including
               suppressed or failed attempts.
    """

    last_event_sequence: str | Unset = UNSET
    session_id: str | Unset = UNSET
    model: str | Unset = UNSET
    context_window_tokens: str | Unset = UNSET
    max_output_tokens: str | Unset = UNSET
    output_reserve_tokens: str | Unset = UNSET
    input_limit_tokens: str | Unset = UNSET
    input_tokens: str | Unset = UNSET
    tokens_reported: bool | Unset = UNSET
    request_bytes: str | Unset = UNSET
    bytes_reported: bool | Unset = UNSET
    trigger_bytes: str | Unset = UNSET
    limits_source: str | Unset = UNSET
    usage_source: str | Unset = UNSET
    compaction_count: str | Unset = UNSET
    compaction_state: str | Unset = UNSET
    last_compaction_id: str | Unset = UNSET
    before_bytes: str | Unset = UNSET
    after_bytes: str | Unset = UNSET
    source_digest: str | Unset = UNSET
    composition: ModelContextComposition | Unset = UNSET
    retention: ModelContextRetention | Unset = UNSET
    compaction_skip_reason: str | Unset = UNSET
    compaction_attempt_count: str | Unset = UNSET
    constraint_count: str | Unset = UNSET
    overflow_recovery_count: str | Unset = UNSET
    latest_compaction_attempt: ModelContextCompactionAttempt | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_event_sequence = self.last_event_sequence

        session_id = self.session_id

        model = self.model

        context_window_tokens = self.context_window_tokens

        max_output_tokens = self.max_output_tokens

        output_reserve_tokens = self.output_reserve_tokens

        input_limit_tokens = self.input_limit_tokens

        input_tokens = self.input_tokens

        tokens_reported = self.tokens_reported

        request_bytes = self.request_bytes

        bytes_reported = self.bytes_reported

        trigger_bytes = self.trigger_bytes

        limits_source = self.limits_source

        usage_source = self.usage_source

        compaction_count = self.compaction_count

        compaction_state = self.compaction_state

        last_compaction_id = self.last_compaction_id

        before_bytes = self.before_bytes

        after_bytes = self.after_bytes

        source_digest = self.source_digest

        composition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.composition, Unset):
            composition = self.composition.to_dict()

        retention: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retention, Unset):
            retention = self.retention.to_dict()

        compaction_skip_reason = self.compaction_skip_reason

        compaction_attempt_count = self.compaction_attempt_count

        constraint_count = self.constraint_count

        overflow_recovery_count = self.overflow_recovery_count

        latest_compaction_attempt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_compaction_attempt, Unset):
            latest_compaction_attempt = self.latest_compaction_attempt.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_event_sequence is not UNSET:
            field_dict["last_event_sequence"] = last_event_sequence
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if model is not UNSET:
            field_dict["model"] = model
        if context_window_tokens is not UNSET:
            field_dict["context_window_tokens"] = context_window_tokens
        if max_output_tokens is not UNSET:
            field_dict["max_output_tokens"] = max_output_tokens
        if output_reserve_tokens is not UNSET:
            field_dict["output_reserve_tokens"] = output_reserve_tokens
        if input_limit_tokens is not UNSET:
            field_dict["input_limit_tokens"] = input_limit_tokens
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if tokens_reported is not UNSET:
            field_dict["tokens_reported"] = tokens_reported
        if request_bytes is not UNSET:
            field_dict["request_bytes"] = request_bytes
        if bytes_reported is not UNSET:
            field_dict["bytes_reported"] = bytes_reported
        if trigger_bytes is not UNSET:
            field_dict["trigger_bytes"] = trigger_bytes
        if limits_source is not UNSET:
            field_dict["limits_source"] = limits_source
        if usage_source is not UNSET:
            field_dict["usage_source"] = usage_source
        if compaction_count is not UNSET:
            field_dict["compaction_count"] = compaction_count
        if compaction_state is not UNSET:
            field_dict["compaction_state"] = compaction_state
        if last_compaction_id is not UNSET:
            field_dict["last_compaction_id"] = last_compaction_id
        if before_bytes is not UNSET:
            field_dict["before_bytes"] = before_bytes
        if after_bytes is not UNSET:
            field_dict["after_bytes"] = after_bytes
        if source_digest is not UNSET:
            field_dict["source_digest"] = source_digest
        if composition is not UNSET:
            field_dict["composition"] = composition
        if retention is not UNSET:
            field_dict["retention"] = retention
        if compaction_skip_reason is not UNSET:
            field_dict["compaction_skip_reason"] = compaction_skip_reason
        if compaction_attempt_count is not UNSET:
            field_dict["compaction_attempt_count"] = compaction_attempt_count
        if constraint_count is not UNSET:
            field_dict["constraint_count"] = constraint_count
        if overflow_recovery_count is not UNSET:
            field_dict["overflow_recovery_count"] = overflow_recovery_count
        if latest_compaction_attempt is not UNSET:
            field_dict["latest_compaction_attempt"] = latest_compaction_attempt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_context_compaction_attempt import (
            ModelContextCompactionAttempt,
        )
        from ..models.model_context_composition import ModelContextComposition
        from ..models.model_context_retention import ModelContextRetention

        d = dict(src_dict)
        last_event_sequence = d.pop("last_event_sequence", UNSET)

        session_id = d.pop("session_id", UNSET)

        model = d.pop("model", UNSET)

        context_window_tokens = d.pop("context_window_tokens", UNSET)

        max_output_tokens = d.pop("max_output_tokens", UNSET)

        output_reserve_tokens = d.pop("output_reserve_tokens", UNSET)

        input_limit_tokens = d.pop("input_limit_tokens", UNSET)

        input_tokens = d.pop("input_tokens", UNSET)

        tokens_reported = d.pop("tokens_reported", UNSET)

        request_bytes = d.pop("request_bytes", UNSET)

        bytes_reported = d.pop("bytes_reported", UNSET)

        trigger_bytes = d.pop("trigger_bytes", UNSET)

        limits_source = d.pop("limits_source", UNSET)

        usage_source = d.pop("usage_source", UNSET)

        compaction_count = d.pop("compaction_count", UNSET)

        compaction_state = d.pop("compaction_state", UNSET)

        last_compaction_id = d.pop("last_compaction_id", UNSET)

        before_bytes = d.pop("before_bytes", UNSET)

        after_bytes = d.pop("after_bytes", UNSET)

        source_digest = d.pop("source_digest", UNSET)

        _composition = d.pop("composition", UNSET)
        composition: ModelContextComposition | Unset
        if isinstance(_composition, Unset):
            composition = UNSET
        else:
            composition = ModelContextComposition.from_dict(_composition)

        _retention = d.pop("retention", UNSET)
        retention: ModelContextRetention | Unset
        if isinstance(_retention, Unset):
            retention = UNSET
        else:
            retention = ModelContextRetention.from_dict(_retention)

        compaction_skip_reason = d.pop("compaction_skip_reason", UNSET)

        compaction_attempt_count = d.pop("compaction_attempt_count", UNSET)

        constraint_count = d.pop("constraint_count", UNSET)

        overflow_recovery_count = d.pop("overflow_recovery_count", UNSET)

        _latest_compaction_attempt = d.pop("latest_compaction_attempt", UNSET)
        latest_compaction_attempt: ModelContextCompactionAttempt | Unset
        if isinstance(_latest_compaction_attempt, Unset):
            latest_compaction_attempt = UNSET
        else:
            latest_compaction_attempt = ModelContextCompactionAttempt.from_dict(
                _latest_compaction_attempt
            )

        model_context_progress = cls(
            last_event_sequence=last_event_sequence,
            session_id=session_id,
            model=model,
            context_window_tokens=context_window_tokens,
            max_output_tokens=max_output_tokens,
            output_reserve_tokens=output_reserve_tokens,
            input_limit_tokens=input_limit_tokens,
            input_tokens=input_tokens,
            tokens_reported=tokens_reported,
            request_bytes=request_bytes,
            bytes_reported=bytes_reported,
            trigger_bytes=trigger_bytes,
            limits_source=limits_source,
            usage_source=usage_source,
            compaction_count=compaction_count,
            compaction_state=compaction_state,
            last_compaction_id=last_compaction_id,
            before_bytes=before_bytes,
            after_bytes=after_bytes,
            source_digest=source_digest,
            composition=composition,
            retention=retention,
            compaction_skip_reason=compaction_skip_reason,
            compaction_attempt_count=compaction_attempt_count,
            constraint_count=constraint_count,
            overflow_recovery_count=overflow_recovery_count,
            latest_compaction_attempt=latest_compaction_attempt,
        )

        model_context_progress.additional_properties = d
        return model_context_progress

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
