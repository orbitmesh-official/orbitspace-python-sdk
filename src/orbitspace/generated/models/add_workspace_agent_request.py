from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_invocation_config import ModelInvocationConfig


T = TypeVar("T", bound="AddWorkspaceAgentRequest")


@_attrs_define
class AddWorkspaceAgentRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        agent_version_id (str | Unset):
        environment_version_id (str | Unset):
        role (str | Unset):
        model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
            and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        key (str | Unset):
        default_coordinator (bool | Unset):
    """

    workspace_id: str | Unset = UNSET
    agent_version_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    role: str | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    key: str | Unset = UNSET
    default_coordinator: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        agent_version_id = self.agent_version_id

        environment_version_id = self.environment_version_id

        role = self.role

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        key = self.key

        default_coordinator = self.default_coordinator

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if role is not UNSET:
            field_dict["role"] = role
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if key is not UNSET:
            field_dict["key"] = key
        if default_coordinator is not UNSET:
            field_dict["default_coordinator"] = default_coordinator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig

        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        agent_version_id = d.pop("agent_version_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        role = d.pop("role", UNSET)

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        key = d.pop("key", UNSET)

        default_coordinator = d.pop("default_coordinator", UNSET)

        add_workspace_agent_request = cls(
            workspace_id=workspace_id,
            agent_version_id=agent_version_id,
            environment_version_id=environment_version_id,
            role=role,
            model_config=model_config,
            key=key,
            default_coordinator=default_coordinator,
        )

        add_workspace_agent_request.additional_properties = d
        return add_workspace_agent_request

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
