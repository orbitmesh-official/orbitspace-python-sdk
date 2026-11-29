from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_invocation_config import ModelInvocationConfig


T = TypeVar("T", bound="ProposePromotionRequest")


@_attrs_define
class ProposePromotionRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        workspace_agent_binding_id (str | Unset):
        goal_id (str | Unset):
        iteration_id (str | Unset):
        to_agent_version_id (str | Unset):
        to_environment_version_id (str | Unset):
        to_model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task
            overrides and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        evaluation_ids (list[str] | Unset):
        expected_binding_state_version (str | Unset):
        reason (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    iteration_id: str | Unset = UNSET
    to_agent_version_id: str | Unset = UNSET
    to_environment_version_id: str | Unset = UNSET
    to_model_config: ModelInvocationConfig | Unset = UNSET
    evaluation_ids: list[str] | Unset = UNSET
    expected_binding_state_version: str | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        workspace_agent_binding_id = self.workspace_agent_binding_id

        goal_id = self.goal_id

        iteration_id = self.iteration_id

        to_agent_version_id = self.to_agent_version_id

        to_environment_version_id = self.to_environment_version_id

        to_model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.to_model_config, Unset):
            to_model_config = self.to_model_config.to_dict()

        evaluation_ids: list[str] | Unset = UNSET
        if not isinstance(self.evaluation_ids, Unset):
            evaluation_ids = self.evaluation_ids

        expected_binding_state_version = self.expected_binding_state_version

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if iteration_id is not UNSET:
            field_dict["iteration_id"] = iteration_id
        if to_agent_version_id is not UNSET:
            field_dict["to_agent_version_id"] = to_agent_version_id
        if to_environment_version_id is not UNSET:
            field_dict["to_environment_version_id"] = to_environment_version_id
        if to_model_config is not UNSET:
            field_dict["to_model_config"] = to_model_config
        if evaluation_ids is not UNSET:
            field_dict["evaluation_ids"] = evaluation_ids
        if expected_binding_state_version is not UNSET:
            field_dict["expected_binding_state_version"] = (
                expected_binding_state_version
            )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig

        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        iteration_id = d.pop("iteration_id", UNSET)

        to_agent_version_id = d.pop("to_agent_version_id", UNSET)

        to_environment_version_id = d.pop("to_environment_version_id", UNSET)

        _to_model_config = d.pop("to_model_config", UNSET)
        to_model_config: ModelInvocationConfig | Unset
        if isinstance(_to_model_config, Unset):
            to_model_config = UNSET
        else:
            to_model_config = ModelInvocationConfig.from_dict(_to_model_config)

        evaluation_ids = cast(list[str], d.pop("evaluation_ids", UNSET))

        expected_binding_state_version = d.pop("expected_binding_state_version", UNSET)

        reason = d.pop("reason", UNSET)

        propose_promotion_request = cls(
            workspace_id=workspace_id,
            workspace_agent_binding_id=workspace_agent_binding_id,
            goal_id=goal_id,
            iteration_id=iteration_id,
            to_agent_version_id=to_agent_version_id,
            to_environment_version_id=to_environment_version_id,
            to_model_config=to_model_config,
            evaluation_ids=evaluation_ids,
            expected_binding_state_version=expected_binding_state_version,
            reason=reason,
        )

        propose_promotion_request.additional_properties = d
        return propose_promotion_request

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
