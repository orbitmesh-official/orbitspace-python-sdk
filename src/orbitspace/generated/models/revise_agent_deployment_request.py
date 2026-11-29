from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_deployment_revision_spec import AgentDeploymentRevisionSpec


T = TypeVar("T", bound="ReviseAgentDeploymentRequest")


@_attrs_define
class ReviseAgentDeploymentRequest:
    """
    Attributes:
        id (str | Unset):
        expected_state_version (str | Unset):
        name (str | Unset):
        description (str | Unset):
        revision (AgentDeploymentRevisionSpec | Unset):
    """

    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    revision: AgentDeploymentRevisionSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_state_version = self.expected_state_version

        name = self.name

        description = self.description

        revision: dict[str, Any] | Unset = UNSET
        if not isinstance(self.revision, Unset):
            revision = self.revision.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_deployment_revision_spec import AgentDeploymentRevisionSpec

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _revision = d.pop("revision", UNSET)
        revision: AgentDeploymentRevisionSpec | Unset
        if isinstance(_revision, Unset):
            revision = UNSET
        else:
            revision = AgentDeploymentRevisionSpec.from_dict(_revision)

        revise_agent_deployment_request = cls(
            id=id,
            expected_state_version=expected_state_version,
            name=name,
            description=description,
            revision=revision,
        )

        revise_agent_deployment_request.additional_properties = d
        return revise_agent_deployment_request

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
