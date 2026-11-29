from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_runtime_policy import MemoryRuntimePolicy


T = TypeVar("T", bound="EffectiveMemoryRuntimePolicy")


@_attrs_define
class EffectiveMemoryRuntimePolicy:
    """
    Attributes:
        task_id (str | Unset):
        workspace_id (str | Unset):
        agent_id (str | Unset):
        use_scopes (list[str] | Unset):
        contribute_scopes (list[str] | Unset):
        sources (list[MemoryRuntimePolicy] | Unset):
    """

    task_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    use_scopes: list[str] | Unset = UNSET
    contribute_scopes: list[str] | Unset = UNSET
    sources: list[MemoryRuntimePolicy] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        task_id = self.task_id

        workspace_id = self.workspace_id

        agent_id = self.agent_id

        use_scopes: list[str] | Unset = UNSET
        if not isinstance(self.use_scopes, Unset):
            use_scopes = self.use_scopes

        contribute_scopes: list[str] | Unset = UNSET
        if not isinstance(self.contribute_scopes, Unset):
            contribute_scopes = self.contribute_scopes

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if use_scopes is not UNSET:
            field_dict["use_scopes"] = use_scopes
        if contribute_scopes is not UNSET:
            field_dict["contribute_scopes"] = contribute_scopes
        if sources is not UNSET:
            field_dict["sources"] = sources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_runtime_policy import MemoryRuntimePolicy

        d = dict(src_dict)
        task_id = d.pop("task_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        agent_id = d.pop("agent_id", UNSET)

        use_scopes = cast(list[str], d.pop("use_scopes", UNSET))

        contribute_scopes = cast(list[str], d.pop("contribute_scopes", UNSET))

        _sources = d.pop("sources", UNSET)
        sources: list[MemoryRuntimePolicy] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = MemoryRuntimePolicy.from_dict(sources_item_data)

                sources.append(sources_item)

        effective_memory_runtime_policy = cls(
            task_id=task_id,
            workspace_id=workspace_id,
            agent_id=agent_id,
            use_scopes=use_scopes,
            contribute_scopes=contribute_scopes,
            sources=sources,
        )

        effective_memory_runtime_policy.additional_properties = d
        return effective_memory_runtime_policy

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
