from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationWebhook")


@_attrs_define
class AutomationWebhook:
    """
    Attributes:
        source_id (str | Unset):
        version_id (str | Unset):
        version (int | Unset):
        state_version (str | Unset):
        signing_secret_ref (str | Unset):
        github_repository_id (str | Unset):
        requests_per_minute (int | Unset):
        ingress_path (str | Unset):
        created_by (str | Unset):
        created_at (datetime.datetime | Unset):
        adapter_id (str | Unset):
        adapter_config_json (str | Unset):
        ingress_url (str | Unset): Absolute public callback URL. May differ from the Console origin.
    """

    source_id: str | Unset = UNSET
    version_id: str | Unset = UNSET
    version: int | Unset = UNSET
    state_version: str | Unset = UNSET
    signing_secret_ref: str | Unset = UNSET
    github_repository_id: str | Unset = UNSET
    requests_per_minute: int | Unset = UNSET
    ingress_path: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    adapter_id: str | Unset = UNSET
    adapter_config_json: str | Unset = UNSET
    ingress_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_id = self.source_id

        version_id = self.version_id

        version = self.version

        state_version = self.state_version

        signing_secret_ref = self.signing_secret_ref

        github_repository_id = self.github_repository_id

        requests_per_minute = self.requests_per_minute

        ingress_path = self.ingress_path

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        adapter_id = self.adapter_id

        adapter_config_json = self.adapter_config_json

        ingress_url = self.ingress_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if version is not UNSET:
            field_dict["version"] = version
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if signing_secret_ref is not UNSET:
            field_dict["signing_secret_ref"] = signing_secret_ref
        if github_repository_id is not UNSET:
            field_dict["github_repository_id"] = github_repository_id
        if requests_per_minute is not UNSET:
            field_dict["requests_per_minute"] = requests_per_minute
        if ingress_path is not UNSET:
            field_dict["ingress_path"] = ingress_path
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if adapter_id is not UNSET:
            field_dict["adapter_id"] = adapter_id
        if adapter_config_json is not UNSET:
            field_dict["adapter_config_json"] = adapter_config_json
        if ingress_url is not UNSET:
            field_dict["ingress_url"] = ingress_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_id = d.pop("source_id", UNSET)

        version_id = d.pop("version_id", UNSET)

        version = d.pop("version", UNSET)

        state_version = d.pop("state_version", UNSET)

        signing_secret_ref = d.pop("signing_secret_ref", UNSET)

        github_repository_id = d.pop("github_repository_id", UNSET)

        requests_per_minute = d.pop("requests_per_minute", UNSET)

        ingress_path = d.pop("ingress_path", UNSET)

        created_by = d.pop("created_by", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        adapter_id = d.pop("adapter_id", UNSET)

        adapter_config_json = d.pop("adapter_config_json", UNSET)

        ingress_url = d.pop("ingress_url", UNSET)

        automation_webhook = cls(
            source_id=source_id,
            version_id=version_id,
            version=version,
            state_version=state_version,
            signing_secret_ref=signing_secret_ref,
            github_repository_id=github_repository_id,
            requests_per_minute=requests_per_minute,
            ingress_path=ingress_path,
            created_by=created_by,
            created_at=created_at,
            adapter_id=adapter_id,
            adapter_config_json=adapter_config_json,
            ingress_url=ingress_url,
        )

        automation_webhook.additional_properties = d
        return automation_webhook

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
