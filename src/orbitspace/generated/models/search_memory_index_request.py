from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_execution import MemoryExecution


T = TypeVar("T", bound="SearchMemoryIndexRequest")


@_attrs_define
class SearchMemoryIndexRequest:
    """
    Attributes:
        query (str | Unset):
        scope (str | Unset):
        agent_id (str | Unset):
        workspace_id (str | Unset):
        task_id (str | Unset):
        kind (str | Unset):
        include_suspicious (bool | Unset):
        limit (int | Unset):
        minimum_score (float | Unset):
        execution (MemoryExecution | Unset): Worker calls require a currently leased Run owned by the credential
            identity.
             This context is transport data, never model-chosen tool arguments.
    """

    query: str | Unset = UNSET
    scope: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    include_suspicious: bool | Unset = UNSET
    limit: int | Unset = UNSET
    minimum_score: float | Unset = UNSET
    execution: MemoryExecution | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        scope = self.scope

        agent_id = self.agent_id

        workspace_id = self.workspace_id

        task_id = self.task_id

        kind = self.kind

        include_suspicious = self.include_suspicious

        limit = self.limit

        minimum_score = self.minimum_score

        execution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution, Unset):
            execution = self.execution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if query is not UNSET:
            field_dict["query"] = query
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
        if include_suspicious is not UNSET:
            field_dict["include_suspicious"] = include_suspicious
        if limit is not UNSET:
            field_dict["limit"] = limit
        if minimum_score is not UNSET:
            field_dict["minimum_score"] = minimum_score
        if execution is not UNSET:
            field_dict["execution"] = execution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_execution import MemoryExecution

        d = dict(src_dict)
        query = d.pop("query", UNSET)

        scope = d.pop("scope", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        kind = d.pop("kind", UNSET)

        include_suspicious = d.pop("include_suspicious", UNSET)

        limit = d.pop("limit", UNSET)

        minimum_score = d.pop("minimum_score", UNSET)

        _execution = d.pop("execution", UNSET)
        execution: MemoryExecution | Unset
        if isinstance(_execution, Unset):
            execution = UNSET
        else:
            execution = MemoryExecution.from_dict(_execution)

        search_memory_index_request = cls(
            query=query,
            scope=scope,
            agent_id=agent_id,
            workspace_id=workspace_id,
            task_id=task_id,
            kind=kind,
            include_suspicious=include_suspicious,
            limit=limit,
            minimum_score=minimum_score,
            execution=execution,
        )

        search_memory_index_request.additional_properties = d
        return search_memory_index_request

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
