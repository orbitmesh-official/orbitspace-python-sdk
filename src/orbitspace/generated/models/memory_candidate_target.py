from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemoryCandidateTarget")


@_attrs_define
class MemoryCandidateTarget:
    """
    Attributes:
        scope (str | Unset):
        agent_id (str | Unset):
        workspace_id (str | Unset):
        task_id (str | Unset):
        kind (str | Unset):
        series_id (str | Unset):
        expected_revision (str | Unset):
        retention_until (datetime.datetime | Unset):
    """

    scope: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    series_id: str | Unset = UNSET
    expected_revision: str | Unset = UNSET
    retention_until: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        agent_id = self.agent_id

        workspace_id = self.workspace_id

        task_id = self.task_id

        kind = self.kind

        series_id = self.series_id

        expected_revision = self.expected_revision

        retention_until: str | Unset = UNSET
        if not isinstance(self.retention_until, Unset):
            retention_until = self.retention_until.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope is not UNSET:
            field_dict["scope"] = scope
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if series_id is not UNSET:
            field_dict["series_id"] = series_id
        if expected_revision is not UNSET:
            field_dict["expected_revision"] = expected_revision
        if retention_until is not UNSET:
            field_dict["retention_until"] = retention_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scope = d.pop("scope", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        kind = d.pop("kind", UNSET)

        series_id = d.pop("series_id", UNSET)

        expected_revision = d.pop("expected_revision", UNSET)

        _retention_until = d.pop("retention_until", UNSET)
        retention_until: datetime.datetime | Unset
        if isinstance(_retention_until, Unset):
            retention_until = UNSET
        else:
            retention_until = isoparse(_retention_until)

        memory_candidate_target = cls(
            scope=scope,
            agent_id=agent_id,
            workspace_id=workspace_id,
            task_id=task_id,
            kind=kind,
            series_id=series_id,
            expected_revision=expected_revision,
            retention_until=retention_until,
        )

        memory_candidate_target.additional_properties = d
        return memory_candidate_target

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
