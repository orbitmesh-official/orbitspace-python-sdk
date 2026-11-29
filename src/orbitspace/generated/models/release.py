from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.goal_deployment_target import GoalDeploymentTarget
    from ..models.release_manifest import ReleaseManifest


T = TypeVar("T", bound="Release")


@_attrs_define
class Release:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        goal_id (str | Unset):
        iteration_id (str | Unset):
        sequence (int | Unset):
        source_revision (str | Unset):
        summary (str | Unset):
        artifact_ids (list[str] | Unset):
        manifest (ReleaseManifest | Unset):
        status (str | Unset):
        deployment_task_id (str | Unset):
        deployment_ref (str | Unset):
        failure_code (str | Unset):
        failure_message (str | Unset):
        state_version (str | Unset):
        released_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        deployment_key (str | Unset):
        rollback_target_release_id (str | Unset):
        rollback_task_id (str | Unset):
        rollback_reason (str | Unset):
        rollback_requested_by (str | Unset):
        rollback_requested_at (datetime.datetime | Unset):
        rollback_requested_state_version (str | Unset):
        rolled_back_at (datetime.datetime | Unset):
        rollback_capable (bool | Unset):
        deployment_target (GoalDeploymentTarget | Unset): Immutable production destination and optimistic concurrency
            precondition.
             An empty expected_current_release_id means a first deployment; it must not
             replace an existing instance. Omission of this message preserves legacy Goals.
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    iteration_id: str | Unset = UNSET
    sequence: int | Unset = UNSET
    source_revision: str | Unset = UNSET
    summary: str | Unset = UNSET
    artifact_ids: list[str] | Unset = UNSET
    manifest: ReleaseManifest | Unset = UNSET
    status: str | Unset = UNSET
    deployment_task_id: str | Unset = UNSET
    deployment_ref: str | Unset = UNSET
    failure_code: str | Unset = UNSET
    failure_message: str | Unset = UNSET
    state_version: str | Unset = UNSET
    released_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    deployment_key: str | Unset = UNSET
    rollback_target_release_id: str | Unset = UNSET
    rollback_task_id: str | Unset = UNSET
    rollback_reason: str | Unset = UNSET
    rollback_requested_by: str | Unset = UNSET
    rollback_requested_at: datetime.datetime | Unset = UNSET
    rollback_requested_state_version: str | Unset = UNSET
    rolled_back_at: datetime.datetime | Unset = UNSET
    rollback_capable: bool | Unset = UNSET
    deployment_target: GoalDeploymentTarget | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        goal_id = self.goal_id

        iteration_id = self.iteration_id

        sequence = self.sequence

        source_revision = self.source_revision

        summary = self.summary

        artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.artifact_ids, Unset):
            artifact_ids = self.artifact_ids

        manifest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manifest, Unset):
            manifest = self.manifest.to_dict()

        status = self.status

        deployment_task_id = self.deployment_task_id

        deployment_ref = self.deployment_ref

        failure_code = self.failure_code

        failure_message = self.failure_message

        state_version = self.state_version

        released_at: str | Unset = UNSET
        if not isinstance(self.released_at, Unset):
            released_at = self.released_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        deployment_key = self.deployment_key

        rollback_target_release_id = self.rollback_target_release_id

        rollback_task_id = self.rollback_task_id

        rollback_reason = self.rollback_reason

        rollback_requested_by = self.rollback_requested_by

        rollback_requested_at: str | Unset = UNSET
        if not isinstance(self.rollback_requested_at, Unset):
            rollback_requested_at = self.rollback_requested_at.isoformat()

        rollback_requested_state_version = self.rollback_requested_state_version

        rolled_back_at: str | Unset = UNSET
        if not isinstance(self.rolled_back_at, Unset):
            rolled_back_at = self.rolled_back_at.isoformat()

        rollback_capable = self.rollback_capable

        deployment_target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment_target, Unset):
            deployment_target = self.deployment_target.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if iteration_id is not UNSET:
            field_dict["iteration_id"] = iteration_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if source_revision is not UNSET:
            field_dict["source_revision"] = source_revision
        if summary is not UNSET:
            field_dict["summary"] = summary
        if artifact_ids is not UNSET:
            field_dict["artifact_ids"] = artifact_ids
        if manifest is not UNSET:
            field_dict["manifest"] = manifest
        if status is not UNSET:
            field_dict["status"] = status
        if deployment_task_id is not UNSET:
            field_dict["deployment_task_id"] = deployment_task_id
        if deployment_ref is not UNSET:
            field_dict["deployment_ref"] = deployment_ref
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if failure_message is not UNSET:
            field_dict["failure_message"] = failure_message
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if released_at is not UNSET:
            field_dict["released_at"] = released_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if deployment_key is not UNSET:
            field_dict["deployment_key"] = deployment_key
        if rollback_target_release_id is not UNSET:
            field_dict["rollback_target_release_id"] = rollback_target_release_id
        if rollback_task_id is not UNSET:
            field_dict["rollback_task_id"] = rollback_task_id
        if rollback_reason is not UNSET:
            field_dict["rollback_reason"] = rollback_reason
        if rollback_requested_by is not UNSET:
            field_dict["rollback_requested_by"] = rollback_requested_by
        if rollback_requested_at is not UNSET:
            field_dict["rollback_requested_at"] = rollback_requested_at
        if rollback_requested_state_version is not UNSET:
            field_dict["rollback_requested_state_version"] = (
                rollback_requested_state_version
            )
        if rolled_back_at is not UNSET:
            field_dict["rolled_back_at"] = rolled_back_at
        if rollback_capable is not UNSET:
            field_dict["rollback_capable"] = rollback_capable
        if deployment_target is not UNSET:
            field_dict["deployment_target"] = deployment_target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_deployment_target import GoalDeploymentTarget
        from ..models.release_manifest import ReleaseManifest

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        iteration_id = d.pop("iteration_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        source_revision = d.pop("source_revision", UNSET)

        summary = d.pop("summary", UNSET)

        artifact_ids = cast(list[str], d.pop("artifact_ids", UNSET))

        _manifest = d.pop("manifest", UNSET)
        manifest: ReleaseManifest | Unset
        if isinstance(_manifest, Unset):
            manifest = UNSET
        else:
            manifest = ReleaseManifest.from_dict(_manifest)

        status = d.pop("status", UNSET)

        deployment_task_id = d.pop("deployment_task_id", UNSET)

        deployment_ref = d.pop("deployment_ref", UNSET)

        failure_code = d.pop("failure_code", UNSET)

        failure_message = d.pop("failure_message", UNSET)

        state_version = d.pop("state_version", UNSET)

        _released_at = d.pop("released_at", UNSET)
        released_at: datetime.datetime | Unset
        if isinstance(_released_at, Unset):
            released_at = UNSET
        else:
            released_at = isoparse(_released_at)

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

        deployment_key = d.pop("deployment_key", UNSET)

        rollback_target_release_id = d.pop("rollback_target_release_id", UNSET)

        rollback_task_id = d.pop("rollback_task_id", UNSET)

        rollback_reason = d.pop("rollback_reason", UNSET)

        rollback_requested_by = d.pop("rollback_requested_by", UNSET)

        _rollback_requested_at = d.pop("rollback_requested_at", UNSET)
        rollback_requested_at: datetime.datetime | Unset
        if isinstance(_rollback_requested_at, Unset):
            rollback_requested_at = UNSET
        else:
            rollback_requested_at = isoparse(_rollback_requested_at)

        rollback_requested_state_version = d.pop(
            "rollback_requested_state_version", UNSET
        )

        _rolled_back_at = d.pop("rolled_back_at", UNSET)
        rolled_back_at: datetime.datetime | Unset
        if isinstance(_rolled_back_at, Unset):
            rolled_back_at = UNSET
        else:
            rolled_back_at = isoparse(_rolled_back_at)

        rollback_capable = d.pop("rollback_capable", UNSET)

        _deployment_target = d.pop("deployment_target", UNSET)
        deployment_target: GoalDeploymentTarget | Unset
        if isinstance(_deployment_target, Unset):
            deployment_target = UNSET
        else:
            deployment_target = GoalDeploymentTarget.from_dict(_deployment_target)

        release = cls(
            id=id,
            tenant_id=tenant_id,
            goal_id=goal_id,
            iteration_id=iteration_id,
            sequence=sequence,
            source_revision=source_revision,
            summary=summary,
            artifact_ids=artifact_ids,
            manifest=manifest,
            status=status,
            deployment_task_id=deployment_task_id,
            deployment_ref=deployment_ref,
            failure_code=failure_code,
            failure_message=failure_message,
            state_version=state_version,
            released_at=released_at,
            created_at=created_at,
            updated_at=updated_at,
            deployment_key=deployment_key,
            rollback_target_release_id=rollback_target_release_id,
            rollback_task_id=rollback_task_id,
            rollback_reason=rollback_reason,
            rollback_requested_by=rollback_requested_by,
            rollback_requested_at=rollback_requested_at,
            rollback_requested_state_version=rollback_requested_state_version,
            rolled_back_at=rolled_back_at,
            rollback_capable=rollback_capable,
            deployment_target=deployment_target,
        )

        release.additional_properties = d
        return release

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
