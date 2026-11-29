from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="A2AAgentSkill")


@_attrs_define
class A2AAgentSkill:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        description (str | Unset):
        tags (list[str] | Unset):
        examples (list[str] | Unset):
        input_modes (list[str] | Unset):
        output_modes (list[str] | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    examples: list[str] | Unset = UNSET
    input_modes: list[str] | Unset = UNSET
    output_modes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        examples: list[str] | Unset = UNSET
        if not isinstance(self.examples, Unset):
            examples = self.examples

        input_modes: list[str] | Unset = UNSET
        if not isinstance(self.input_modes, Unset):
            input_modes = self.input_modes

        output_modes: list[str] | Unset = UNSET
        if not isinstance(self.output_modes, Unset):
            output_modes = self.output_modes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if examples is not UNSET:
            field_dict["examples"] = examples
        if input_modes is not UNSET:
            field_dict["input_modes"] = input_modes
        if output_modes is not UNSET:
            field_dict["output_modes"] = output_modes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        examples = cast(list[str], d.pop("examples", UNSET))

        input_modes = cast(list[str], d.pop("input_modes", UNSET))

        output_modes = cast(list[str], d.pop("output_modes", UNSET))

        a2a_agent_skill = cls(
            id=id,
            name=name,
            description=description,
            tags=tags,
            examples=examples,
            input_modes=input_modes,
            output_modes=output_modes,
        )

        a2a_agent_skill.additional_properties = d
        return a2a_agent_skill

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
