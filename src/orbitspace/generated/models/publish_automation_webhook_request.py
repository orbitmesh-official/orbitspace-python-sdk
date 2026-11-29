from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishAutomationWebhookRequest")


@_attrs_define
class PublishAutomationWebhookRequest:
    """
    Attributes:
        source_id (str | Unset):
        expected_state_version (str | Unset):
        signing_secret_ref (str | Unset):
        github_repository_id (str | Unset): Required for github. Decimal ID, never a floating point JSON number.
        requests_per_minute (int | Unset):
        adapter_id (str | Unset):
        adapter_config_json (str | Unset):
    """

    source_id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    signing_secret_ref: str | Unset = UNSET
    github_repository_id: str | Unset = UNSET
    requests_per_minute: int | Unset = UNSET
    adapter_id: str | Unset = UNSET
    adapter_config_json: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        expected_state_version = self.expected_state_version

        signing_secret_ref = self.signing_secret_ref

        github_repository_id = self.github_repository_id

        requests_per_minute = self.requests_per_minute

        adapter_id = self.adapter_id

        adapter_config_json = self.adapter_config_json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if signing_secret_ref is not UNSET:
            field_dict["signing_secret_ref"] = signing_secret_ref
        if github_repository_id is not UNSET:
            field_dict["github_repository_id"] = github_repository_id
        if requests_per_minute is not UNSET:
            field_dict["requests_per_minute"] = requests_per_minute
        if adapter_id is not UNSET:
            field_dict["adapter_id"] = adapter_id
        if adapter_config_json is not UNSET:
            field_dict["adapter_config_json"] = adapter_config_json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        signing_secret_ref = d.pop("signing_secret_ref", UNSET)

        github_repository_id = d.pop("github_repository_id", UNSET)

        requests_per_minute = d.pop("requests_per_minute", UNSET)

        adapter_id = d.pop("adapter_id", UNSET)

        adapter_config_json = d.pop("adapter_config_json", UNSET)

        publish_automation_webhook_request = cls(
            source_id=source_id,
            expected_state_version=expected_state_version,
            signing_secret_ref=signing_secret_ref,
            github_repository_id=github_repository_id,
            requests_per_minute=requests_per_minute,
            adapter_id=adapter_id,
            adapter_config_json=adapter_config_json,
        )

        publish_automation_webhook_request.additional_properties = d
        return publish_automation_webhook_request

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
