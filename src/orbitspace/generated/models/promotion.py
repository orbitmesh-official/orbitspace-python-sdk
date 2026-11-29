from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_invocation_config import ModelInvocationConfig


T = TypeVar("T", bound="Promotion")


@_attrs_define
class Promotion:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        workspace_id (str | Unset):
        workspace_agent_binding_id (str | Unset):
        goal_id (str | Unset):
        iteration_id (str | Unset):
        from_agent_version_id (str | Unset):
        from_environment_version_id (str | Unset):
        to_agent_version_id (str | Unset):
        to_environment_version_id (str | Unset):
        to_model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task
            overrides and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        evaluation_ids (list[str] | Unset):
        status (str | Unset):
        expected_binding_state_version (str | Unset):
        reason (str | Unset):
        decided_by (str | Unset):
        decided_at (datetime.datetime | Unset):
        applied_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        from_model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task
            overrides and the
             effective Run snapshot. reasoning_effort is a provider-advertised identifier
             such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
             provider's evolving vocabulary into a protobuf enum. Empty Task fields
             inherit the Agent/provider default.
        rolled_back_by (str | Unset):
        rolled_back_at (datetime.datetime | Unset):
        rollback_reason (str | Unset):
        rollback_binding_state_version (str | Unset):
        rollback_capable (bool | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    iteration_id: str | Unset = UNSET
    from_agent_version_id: str | Unset = UNSET
    from_environment_version_id: str | Unset = UNSET
    to_agent_version_id: str | Unset = UNSET
    to_environment_version_id: str | Unset = UNSET
    to_model_config: ModelInvocationConfig | Unset = UNSET
    evaluation_ids: list[str] | Unset = UNSET
    status: str | Unset = UNSET
    expected_binding_state_version: str | Unset = UNSET
    reason: str | Unset = UNSET
    decided_by: str | Unset = UNSET
    decided_at: datetime.datetime | Unset = UNSET
    applied_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    from_model_config: ModelInvocationConfig | Unset = UNSET
    rolled_back_by: str | Unset = UNSET
    rolled_back_at: datetime.datetime | Unset = UNSET
    rollback_reason: str | Unset = UNSET
    rollback_binding_state_version: str | Unset = UNSET
    rollback_capable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        workspace_id = self.workspace_id

        workspace_agent_binding_id = self.workspace_agent_binding_id

        goal_id = self.goal_id

        iteration_id = self.iteration_id

        from_agent_version_id = self.from_agent_version_id

        from_environment_version_id = self.from_environment_version_id

        to_agent_version_id = self.to_agent_version_id

        to_environment_version_id = self.to_environment_version_id

        to_model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.to_model_config, Unset):
            to_model_config = self.to_model_config.to_dict()

        evaluation_ids: list[str] | Unset = UNSET
        if not isinstance(self.evaluation_ids, Unset):
            evaluation_ids = self.evaluation_ids

        status = self.status

        expected_binding_state_version = self.expected_binding_state_version

        reason = self.reason

        decided_by = self.decided_by

        decided_at: str | Unset = UNSET
        if not isinstance(self.decided_at, Unset):
            decided_at = self.decided_at.isoformat()

        applied_at: str | Unset = UNSET
        if not isinstance(self.applied_at, Unset):
            applied_at = self.applied_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        from_model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.from_model_config, Unset):
            from_model_config = self.from_model_config.to_dict()

        rolled_back_by = self.rolled_back_by

        rolled_back_at: str | Unset = UNSET
        if not isinstance(self.rolled_back_at, Unset):
            rolled_back_at = self.rolled_back_at.isoformat()

        rollback_reason = self.rollback_reason

        rollback_binding_state_version = self.rollback_binding_state_version

        rollback_capable = self.rollback_capable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if iteration_id is not UNSET:
            field_dict["iteration_id"] = iteration_id
        if from_agent_version_id is not UNSET:
            field_dict["from_agent_version_id"] = from_agent_version_id
        if from_environment_version_id is not UNSET:
            field_dict["from_environment_version_id"] = from_environment_version_id
        if to_agent_version_id is not UNSET:
            field_dict["to_agent_version_id"] = to_agent_version_id
        if to_environment_version_id is not UNSET:
            field_dict["to_environment_version_id"] = to_environment_version_id
        if to_model_config is not UNSET:
            field_dict["to_model_config"] = to_model_config
        if evaluation_ids is not UNSET:
            field_dict["evaluation_ids"] = evaluation_ids
        if status is not UNSET:
            field_dict["status"] = status
        if expected_binding_state_version is not UNSET:
            field_dict["expected_binding_state_version"] = (
                expected_binding_state_version
            )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if decided_by is not UNSET:
            field_dict["decided_by"] = decided_by
        if decided_at is not UNSET:
            field_dict["decided_at"] = decided_at
        if applied_at is not UNSET:
            field_dict["applied_at"] = applied_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if from_model_config is not UNSET:
            field_dict["from_model_config"] = from_model_config
        if rolled_back_by is not UNSET:
            field_dict["rolled_back_by"] = rolled_back_by
        if rolled_back_at is not UNSET:
            field_dict["rolled_back_at"] = rolled_back_at
        if rollback_reason is not UNSET:
            field_dict["rollback_reason"] = rollback_reason
        if rollback_binding_state_version is not UNSET:
            field_dict["rollback_binding_state_version"] = (
                rollback_binding_state_version
            )
        if rollback_capable is not UNSET:
            field_dict["rollback_capable"] = rollback_capable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_invocation_config import ModelInvocationConfig

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        iteration_id = d.pop("iteration_id", UNSET)

        from_agent_version_id = d.pop("from_agent_version_id", UNSET)

        from_environment_version_id = d.pop("from_environment_version_id", UNSET)

        to_agent_version_id = d.pop("to_agent_version_id", UNSET)

        to_environment_version_id = d.pop("to_environment_version_id", UNSET)

        _to_model_config = d.pop("to_model_config", UNSET)
        to_model_config: ModelInvocationConfig | Unset
        if isinstance(_to_model_config, Unset):
            to_model_config = UNSET
        else:
            to_model_config = ModelInvocationConfig.from_dict(_to_model_config)

        evaluation_ids = cast(list[str], d.pop("evaluation_ids", UNSET))

        status = d.pop("status", UNSET)

        expected_binding_state_version = d.pop("expected_binding_state_version", UNSET)

        reason = d.pop("reason", UNSET)

        decided_by = d.pop("decided_by", UNSET)

        _decided_at = d.pop("decided_at", UNSET)
        decided_at: datetime.datetime | Unset
        if isinstance(_decided_at, Unset):
            decided_at = UNSET
        else:
            decided_at = isoparse(_decided_at)

        _applied_at = d.pop("applied_at", UNSET)
        applied_at: datetime.datetime | Unset
        if isinstance(_applied_at, Unset):
            applied_at = UNSET
        else:
            applied_at = isoparse(_applied_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        _from_model_config = d.pop("from_model_config", UNSET)
        from_model_config: ModelInvocationConfig | Unset
        if isinstance(_from_model_config, Unset):
            from_model_config = UNSET
        else:
            from_model_config = ModelInvocationConfig.from_dict(_from_model_config)

        rolled_back_by = d.pop("rolled_back_by", UNSET)

        _rolled_back_at = d.pop("rolled_back_at", UNSET)
        rolled_back_at: datetime.datetime | Unset
        if isinstance(_rolled_back_at, Unset):
            rolled_back_at = UNSET
        else:
            rolled_back_at = isoparse(_rolled_back_at)

        rollback_reason = d.pop("rollback_reason", UNSET)

        rollback_binding_state_version = d.pop("rollback_binding_state_version", UNSET)

        rollback_capable = d.pop("rollback_capable", UNSET)

        promotion = cls(
            id=id,
            tenant_id=tenant_id,
            workspace_id=workspace_id,
            workspace_agent_binding_id=workspace_agent_binding_id,
            goal_id=goal_id,
            iteration_id=iteration_id,
            from_agent_version_id=from_agent_version_id,
            from_environment_version_id=from_environment_version_id,
            to_agent_version_id=to_agent_version_id,
            to_environment_version_id=to_environment_version_id,
            to_model_config=to_model_config,
            evaluation_ids=evaluation_ids,
            status=status,
            expected_binding_state_version=expected_binding_state_version,
            reason=reason,
            decided_by=decided_by,
            decided_at=decided_at,
            applied_at=applied_at,
            created_at=created_at,
            updated_at=updated_at,
            from_model_config=from_model_config,
            rolled_back_by=rolled_back_by,
            rolled_back_at=rolled_back_at,
            rollback_reason=rollback_reason,
            rollback_binding_state_version=rollback_binding_state_version,
            rollback_capable=rollback_capable,
        )

        promotion.additional_properties = d
        return promotion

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
