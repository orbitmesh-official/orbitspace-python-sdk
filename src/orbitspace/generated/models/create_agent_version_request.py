from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_profile import ModelProfile


T = TypeVar("T", bound="CreateAgentVersionRequest")


@_attrs_define
class CreateAgentVersionRequest:
    """
    Attributes:
        agent_id (str | Unset):
        version (int | Unset):
        instructions (str | Unset):
        model_profile (ModelProfile | Unset): ModelProfile is immutable execution routing metadata plus the effective
            model
             invocation configuration. It never contains a credential value; every
             secret_ref is resolved by the Agent Runtime immediately before the AgentEngine
             invocation starts.
        model_policy_ref (str | Unset):
    """

    agent_id: str | Unset = UNSET
    version: int | Unset = UNSET
    instructions: str | Unset = UNSET
    model_profile: ModelProfile | Unset = UNSET
    model_policy_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        version = self.version

        instructions = self.instructions

        model_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_profile, Unset):
            model_profile = self.model_profile.to_dict()

        model_policy_ref = self.model_policy_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if version is not UNSET:
            field_dict["version"] = version
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if model_profile is not UNSET:
            field_dict["model_profile"] = model_profile
        if model_policy_ref is not UNSET:
            field_dict["model_policy_ref"] = model_policy_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_profile import ModelProfile

        d = dict(src_dict)
        agent_id = d.pop("agent_id", UNSET)

        version = d.pop("version", UNSET)

        instructions = d.pop("instructions", UNSET)

        _model_profile = d.pop("model_profile", UNSET)
        model_profile: ModelProfile | Unset
        if isinstance(_model_profile, Unset):
            model_profile = UNSET
        else:
            model_profile = ModelProfile.from_dict(_model_profile)

        model_policy_ref = d.pop("model_policy_ref", UNSET)

        create_agent_version_request = cls(
            agent_id=agent_id,
            version=version,
            instructions=instructions,
            model_profile=model_profile,
            model_policy_ref=model_policy_ref,
        )

        create_agent_version_request.additional_properties = d
        return create_agent_version_request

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
