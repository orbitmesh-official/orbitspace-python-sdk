from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TenantPlanSummary")


@_attrs_define
class TenantPlanSummary:
    """Read-only team navigation metadata. This does not grant billing authority.

    Attributes:
        plan_id (str | Unset):
        plan_key (str | Unset):
        plan_name (str | Unset):
        plan_version (str | Unset):
        state (str | Unset): active, expired, or unassigned. Future-effective subscriptions are excluded.
        expires_at (datetime.datetime | Unset):
    """

    plan_id: str | Unset = UNSET
    plan_key: str | Unset = UNSET
    plan_name: str | Unset = UNSET
    plan_version: str | Unset = UNSET
    state: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan_id = self.plan_id

        plan_key = self.plan_key

        plan_name = self.plan_name

        plan_version = self.plan_version

        state = self.state

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if plan_id is not UNSET:
            field_dict["plan_id"] = plan_id
        if plan_key is not UNSET:
            field_dict["plan_key"] = plan_key
        if plan_name is not UNSET:
            field_dict["plan_name"] = plan_name
        if plan_version is not UNSET:
            field_dict["plan_version"] = plan_version
        if state is not UNSET:
            field_dict["state"] = state
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plan_id = d.pop("plan_id", UNSET)

        plan_key = d.pop("plan_key", UNSET)

        plan_name = d.pop("plan_name", UNSET)

        plan_version = d.pop("plan_version", UNSET)

        state = d.pop("state", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        tenant_plan_summary = cls(
            plan_id=plan_id,
            plan_key=plan_key,
            plan_name=plan_name,
            plan_version=plan_version,
            state=state,
            expires_at=expires_at,
        )

        tenant_plan_summary.additional_properties = d
        return tenant_plan_summary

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
