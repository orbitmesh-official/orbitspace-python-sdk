from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishAutomationRequest")


@_attrs_define
class PublishAutomationRequest:
    """
    Attributes:
        source_id (str | Unset):
        id (str | Unset):
        name (str | Unset):
        deployment_id (str | Unset):
        execution_identity_id (str | Unset):
        rule_json (str | Unset): JSON encodes typed rule values without double-precision ID truncation.
        max_concurrency (int | Unset):
        expected_state_version (str | Unset):
        overlap_policy (str | Unset): queue (default) or skip when this rule has reached max_concurrency.
        input_mapping_json (str | Unset): Omitted mapping preserves the legacy event wrapper.
        target_adapter (str | Unset): Omitted means agent-deployment.task.v1. Unsupported adapters are rejected.
        repository_input_json (str | Unset): Optional trusted source-revision adapter and fixed Workspace binding.
        result_delivery_json (str | Unset): Optional result adapter. github.review.v1 requires a PR-only event rule.
    """

    source_id: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    deployment_id: str | Unset = UNSET
    execution_identity_id: str | Unset = UNSET
    rule_json: str | Unset = UNSET
    max_concurrency: int | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    overlap_policy: str | Unset = UNSET
    input_mapping_json: str | Unset = UNSET
    target_adapter: str | Unset = UNSET
    repository_input_json: str | Unset = UNSET
    result_delivery_json: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        id = self.id

        name = self.name

        deployment_id = self.deployment_id

        execution_identity_id = self.execution_identity_id

        rule_json = self.rule_json

        max_concurrency = self.max_concurrency

        expected_state_version = self.expected_state_version

        overlap_policy = self.overlap_policy

        input_mapping_json = self.input_mapping_json

        target_adapter = self.target_adapter

        repository_input_json = self.repository_input_json

        result_delivery_json = self.result_delivery_json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if deployment_id is not UNSET:
            field_dict["deployment_id"] = deployment_id
        if execution_identity_id is not UNSET:
            field_dict["execution_identity_id"] = execution_identity_id
        if rule_json is not UNSET:
            field_dict["rule_json"] = rule_json
        if max_concurrency is not UNSET:
            field_dict["max_concurrency"] = max_concurrency
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if overlap_policy is not UNSET:
            field_dict["overlap_policy"] = overlap_policy
        if input_mapping_json is not UNSET:
            field_dict["input_mapping_json"] = input_mapping_json
        if target_adapter is not UNSET:
            field_dict["target_adapter"] = target_adapter
        if repository_input_json is not UNSET:
            field_dict["repository_input_json"] = repository_input_json
        if result_delivery_json is not UNSET:
            field_dict["result_delivery_json"] = result_delivery_json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        deployment_id = d.pop("deployment_id", UNSET)

        execution_identity_id = d.pop("execution_identity_id", UNSET)

        rule_json = d.pop("rule_json", UNSET)

        max_concurrency = d.pop("max_concurrency", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        overlap_policy = d.pop("overlap_policy", UNSET)

        input_mapping_json = d.pop("input_mapping_json", UNSET)

        target_adapter = d.pop("target_adapter", UNSET)

        repository_input_json = d.pop("repository_input_json", UNSET)

        result_delivery_json = d.pop("result_delivery_json", UNSET)

        publish_automation_request = cls(
            source_id=source_id,
            id=id,
            name=name,
            deployment_id=deployment_id,
            execution_identity_id=execution_identity_id,
            rule_json=rule_json,
            max_concurrency=max_concurrency,
            expected_state_version=expected_state_version,
            overlap_policy=overlap_policy,
            input_mapping_json=input_mapping_json,
            target_adapter=target_adapter,
            repository_input_json=repository_input_json,
            result_delivery_json=result_delivery_json,
        )

        publish_automation_request.additional_properties = d
        return publish_automation_request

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
