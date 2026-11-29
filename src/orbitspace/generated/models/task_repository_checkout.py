from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskRepositoryCheckout")


@_attrs_define
class TaskRepositoryCheckout:
    """
    Attributes:
        binding_id (str | Unset):
        repository_id (str | Unset):
        key (str | Unset):
        mount_path (str | Unset):
        remote_url (str | Unset):
        source_ref (str | Unset):
        resolved_commit (str | Unset):
        primary (bool | Unset):
        binding_state_version (str | Unset):
        connection_id (str | Unset):
        repository_grant_id (str | Unset):
        access_mode (str | Unset):
        grant_state_version (str | Unset):
        resolved_ref (str | Unset):
        credential_required (bool | Unset):
        comparison_commit (str | Unset): Trusted orchestration may pin a second read-only snapshot for comparison.
             Runtime fetches this object without moving the checkout's HEAD.
        comparison_ref (str | Unset):
    """

    binding_id: str | Unset = UNSET
    repository_id: str | Unset = UNSET
    key: str | Unset = UNSET
    mount_path: str | Unset = UNSET
    remote_url: str | Unset = UNSET
    source_ref: str | Unset = UNSET
    resolved_commit: str | Unset = UNSET
    primary: bool | Unset = UNSET
    binding_state_version: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    repository_grant_id: str | Unset = UNSET
    access_mode: str | Unset = UNSET
    grant_state_version: str | Unset = UNSET
    resolved_ref: str | Unset = UNSET
    credential_required: bool | Unset = UNSET
    comparison_commit: str | Unset = UNSET
    comparison_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding_id = self.binding_id

        repository_id = self.repository_id

        key = self.key

        mount_path = self.mount_path

        remote_url = self.remote_url

        source_ref = self.source_ref

        resolved_commit = self.resolved_commit

        primary = self.primary

        binding_state_version = self.binding_state_version

        connection_id = self.connection_id

        repository_grant_id = self.repository_grant_id

        access_mode = self.access_mode

        grant_state_version = self.grant_state_version

        resolved_ref = self.resolved_ref

        credential_required = self.credential_required

        comparison_commit = self.comparison_commit

        comparison_ref = self.comparison_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if binding_id is not UNSET:
            field_dict["binding_id"] = binding_id
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if key is not UNSET:
            field_dict["key"] = key
        if mount_path is not UNSET:
            field_dict["mount_path"] = mount_path
        if remote_url is not UNSET:
            field_dict["remote_url"] = remote_url
        if source_ref is not UNSET:
            field_dict["source_ref"] = source_ref
        if resolved_commit is not UNSET:
            field_dict["resolved_commit"] = resolved_commit
        if primary is not UNSET:
            field_dict["primary"] = primary
        if binding_state_version is not UNSET:
            field_dict["binding_state_version"] = binding_state_version
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if repository_grant_id is not UNSET:
            field_dict["repository_grant_id"] = repository_grant_id
        if access_mode is not UNSET:
            field_dict["access_mode"] = access_mode
        if grant_state_version is not UNSET:
            field_dict["grant_state_version"] = grant_state_version
        if resolved_ref is not UNSET:
            field_dict["resolved_ref"] = resolved_ref
        if credential_required is not UNSET:
            field_dict["credential_required"] = credential_required
        if comparison_commit is not UNSET:
            field_dict["comparison_commit"] = comparison_commit
        if comparison_ref is not UNSET:
            field_dict["comparison_ref"] = comparison_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        binding_id = d.pop("binding_id", UNSET)

        repository_id = d.pop("repository_id", UNSET)

        key = d.pop("key", UNSET)

        mount_path = d.pop("mount_path", UNSET)

        remote_url = d.pop("remote_url", UNSET)

        source_ref = d.pop("source_ref", UNSET)

        resolved_commit = d.pop("resolved_commit", UNSET)

        primary = d.pop("primary", UNSET)

        binding_state_version = d.pop("binding_state_version", UNSET)

        connection_id = d.pop("connection_id", UNSET)

        repository_grant_id = d.pop("repository_grant_id", UNSET)

        access_mode = d.pop("access_mode", UNSET)

        grant_state_version = d.pop("grant_state_version", UNSET)

        resolved_ref = d.pop("resolved_ref", UNSET)

        credential_required = d.pop("credential_required", UNSET)

        comparison_commit = d.pop("comparison_commit", UNSET)

        comparison_ref = d.pop("comparison_ref", UNSET)

        task_repository_checkout = cls(
            binding_id=binding_id,
            repository_id=repository_id,
            key=key,
            mount_path=mount_path,
            remote_url=remote_url,
            source_ref=source_ref,
            resolved_commit=resolved_commit,
            primary=primary,
            binding_state_version=binding_state_version,
            connection_id=connection_id,
            repository_grant_id=repository_grant_id,
            access_mode=access_mode,
            grant_state_version=grant_state_version,
            resolved_ref=resolved_ref,
            credential_required=credential_required,
            comparison_commit=comparison_commit,
            comparison_ref=comparison_ref,
        )

        task_repository_checkout.additional_properties = d
        return task_repository_checkout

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
