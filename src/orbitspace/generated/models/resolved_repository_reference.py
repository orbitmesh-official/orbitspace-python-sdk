from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResolvedRepositoryReference")


@_attrs_define
class ResolvedRepositoryReference:
    """
    Attributes:
        repository_id (str | Unset):
        requested_ref (str | Unset):
        resolved_ref (str | Unset):
        commit (str | Unset):
        resolved_at (datetime.datetime | Unset):
    """

    repository_id: str | Unset = UNSET
    requested_ref: str | Unset = UNSET
    resolved_ref: str | Unset = UNSET
    commit: str | Unset = UNSET
    resolved_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository_id = self.repository_id

        requested_ref = self.requested_ref

        resolved_ref = self.resolved_ref

        commit = self.commit

        resolved_at: str | Unset = UNSET
        if not isinstance(self.resolved_at, Unset):
            resolved_at = self.resolved_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if requested_ref is not UNSET:
            field_dict["requested_ref"] = requested_ref
        if resolved_ref is not UNSET:
            field_dict["resolved_ref"] = resolved_ref
        if commit is not UNSET:
            field_dict["commit"] = commit
        if resolved_at is not UNSET:
            field_dict["resolved_at"] = resolved_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository_id = d.pop("repository_id", UNSET)

        requested_ref = d.pop("requested_ref", UNSET)

        resolved_ref = d.pop("resolved_ref", UNSET)

        commit = d.pop("commit", UNSET)

        _resolved_at = d.pop("resolved_at", UNSET)
        resolved_at: datetime.datetime | Unset
        if isinstance(_resolved_at, Unset):
            resolved_at = UNSET
        else:
            resolved_at = isoparse(_resolved_at)

        resolved_repository_reference = cls(
            repository_id=repository_id,
            requested_ref=requested_ref,
            resolved_ref=resolved_ref,
            commit=commit,
            resolved_at=resolved_at,
        )

        resolved_repository_reference.additional_properties = d
        return resolved_repository_reference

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
