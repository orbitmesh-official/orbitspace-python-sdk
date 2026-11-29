from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_invocation_config import ModelInvocationConfig


T = TypeVar("T", bound="TaskParticipant")


@_attrs_define
class TaskParticipant:
    """TaskParticipant selects an immutable Agent Version and optionally overrides
    its provider-advertised model and reasoning effort for this Task.

       Attributes:
           agent_version_id (str | Unset):
           model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
               and the
                effective Run snapshot. reasoning_effort is a provider-advertised identifier
                such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
                provider's evolving vocabulary into a protobuf enum. Empty Task fields
                inherit the Agent/provider default.
           default_model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task
               overrides and the
                effective Run snapshot. reasoning_effort is a provider-advertised identifier
                such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
                provider's evolving vocabulary into a protobuf enum. Empty Task fields
                inherit the Agent/provider default.
           workspace_agent_binding_id (str | Unset): When selected from a Workspace team these fields pin delegation to the
                participant's authorized execution and shared-memory boundary.
           workspace_id (str | Unset):
           environment_version_id (str | Unset):
           role (str | Unset):
           delegation_grant_id (str | Unset): Server-resolved authorization snapshot for a participant in another
                persistent Workspace. Request callers must leave these fields empty.
           delegation_grant_state_version (str | Unset):
           delegation_grant_max_depth (int | Unset):
           delegation_grant_token_budget (str | Unset):
           delegation_grant_cost_budget_microunits (str | Unset):
           delegation_grant_compute_budget_ms (str | Unset):
           delegation_grant_expires_at (datetime.datetime | Unset):
           delegation_grant_cost_budget_currency (str | Unset):
    """

    agent_version_id: str | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    default_model_config: ModelInvocationConfig | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    environment_version_id: str | Unset = UNSET
    role: str | Unset = UNSET
    delegation_grant_id: str | Unset = UNSET
    delegation_grant_state_version: str | Unset = UNSET
    delegation_grant_max_depth: int | Unset = UNSET
    delegation_grant_token_budget: str | Unset = UNSET
    delegation_grant_cost_budget_microunits: str | Unset = UNSET
    delegation_grant_compute_budget_ms: str | Unset = UNSET
    delegation_grant_expires_at: datetime.datetime | Unset = UNSET
    delegation_grant_cost_budget_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_version_id = self.agent_version_id

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        default_model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.default_model_config, Unset):
            default_model_config = self.default_model_config.to_dict()

        workspace_agent_binding_id = self.workspace_agent_binding_id

        workspace_id = self.workspace_id

        environment_version_id = self.environment_version_id

        role = self.role

        delegation_grant_id = self.delegation_grant_id

        delegation_grant_state_version = self.delegation_grant_state_version

        delegation_grant_max_depth = self.delegation_grant_max_depth

        delegation_grant_token_budget = self.delegation_grant_token_budget

        delegation_grant_cost_budget_microunits = (
            self.delegation_grant_cost_budget_microunits
        )

        delegation_grant_compute_budget_ms = self.delegation_grant_compute_budget_ms

        delegation_grant_expires_at: str | Unset = UNSET
        if not isinstance(self.delegation_grant_expires_at, Unset):
            delegation_grant_expires_at = self.delegation_grant_expires_at.isoformat()

        delegation_grant_cost_budget_currency = (
            self.delegation_grant_cost_budget_currency
        )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_version_id is not UNSET:
            field_dict["agent_version_id"] = agent_version_id
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if default_model_config is not UNSET:
            field_dict["default_model_config"] = default_model_config
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if environment_version_id is not UNSET:
            field_dict["environment_version_id"] = environment_version_id
        if role is not UNSET:
            field_dict["role"] = role
        if delegation_grant_id is not UNSET:
            field_dict["delegation_grant_id"] = delegation_grant_id
        if delegation_grant_state_version is not UNSET:
            field_dict["delegation_grant_state_version"] = (
                delegation_grant_state_version
            )
        if delegation_grant_max_depth is not UNSET:
            field_dict["delegation_grant_max_depth"] = delegation_grant_max_depth
        if delegation_grant_token_budget is not UNSET:
            field_dict["delegation_grant_token_budget"] = delegation_grant_token_budget
        if delegation_grant_cost_budget_microunits is not UNSET:
            field_dict["delegation_grant_cost_budget_microunits"] = (
                delegation_grant_cost_budget_microunits
            )
        if delegation_grant_compute_budget_ms is not UNSET:
            field_dict["delegation_grant_compute_budget_ms"] = (
                delegation_grant_compute_budget_ms
            )
        if delegation_grant_expires_at is not UNSET:
            field_dict["delegation_grant_expires_at"] = delegation_grant_expires_at
        if delegation_grant_cost_budget_currency is not UNSET:
            field_dict["delegation_grant_cost_budget_currency"] = (
                delegation_grant_cost_budget_currency
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig

        d = dict(src_dict)
        agent_version_id = d.pop("agent_version_id", UNSET)

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        _default_model_config = d.pop("default_model_config", UNSET)
        default_model_config: ModelInvocationConfig | Unset
        if isinstance(_default_model_config, Unset):
            default_model_config = UNSET
        else:
            default_model_config = ModelInvocationConfig.from_dict(
                _default_model_config
            )

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        environment_version_id = d.pop("environment_version_id", UNSET)

        role = d.pop("role", UNSET)

        delegation_grant_id = d.pop("delegation_grant_id", UNSET)

        delegation_grant_state_version = d.pop("delegation_grant_state_version", UNSET)

        delegation_grant_max_depth = d.pop("delegation_grant_max_depth", UNSET)

        delegation_grant_token_budget = d.pop("delegation_grant_token_budget", UNSET)

        delegation_grant_cost_budget_microunits = d.pop(
            "delegation_grant_cost_budget_microunits", UNSET
        )

        delegation_grant_compute_budget_ms = d.pop(
            "delegation_grant_compute_budget_ms", UNSET
        )

        _delegation_grant_expires_at = d.pop("delegation_grant_expires_at", UNSET)
        delegation_grant_expires_at: datetime.datetime | Unset
        if isinstance(_delegation_grant_expires_at, Unset):
            delegation_grant_expires_at = UNSET
        else:
            delegation_grant_expires_at = isoparse(_delegation_grant_expires_at)

        delegation_grant_cost_budget_currency = d.pop(
            "delegation_grant_cost_budget_currency", UNSET
        )

        task_participant = cls(
            agent_version_id=agent_version_id,
            model_config=model_config,
            default_model_config=default_model_config,
            workspace_agent_binding_id=workspace_agent_binding_id,
            workspace_id=workspace_id,
            environment_version_id=environment_version_id,
            role=role,
            delegation_grant_id=delegation_grant_id,
            delegation_grant_state_version=delegation_grant_state_version,
            delegation_grant_max_depth=delegation_grant_max_depth,
            delegation_grant_token_budget=delegation_grant_token_budget,
            delegation_grant_cost_budget_microunits=delegation_grant_cost_budget_microunits,
            delegation_grant_compute_budget_ms=delegation_grant_compute_budget_ms,
            delegation_grant_expires_at=delegation_grant_expires_at,
            delegation_grant_cost_budget_currency=delegation_grant_cost_budget_currency,
        )

        task_participant.additional_properties = d
        return task_participant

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
