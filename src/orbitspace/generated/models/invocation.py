from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invocation_execution_snapshot import InvocationExecutionSnapshot
    from ..models.invocation_input import InvocationInput
    from ..models.invocation_output import InvocationOutput
    from ..models.invocation_progress import InvocationProgress
    from ..models.invocation_usage import InvocationUsage


T = TypeVar("T", bound="Invocation")


@_attrs_define
class Invocation:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        deployment_id (str | Unset):
        deployment_revision_id (str | Unset):
        deployment_revision (int | Unset):
        integration_client_id (str | Unset):
        actor_identity_id (str | Unset):
        idempotency_key (str | Unset):
        external_subject_hash (str | Unset):
        input_ (InvocationInput | Unset):
        input_artifact_ids (list[str] | Unset):
        execution_snapshot (InvocationExecutionSnapshot | Unset):
        status (str | Unset):
        progress (InvocationProgress | Unset):
        output (InvocationOutput | Unset):
        output_artifact_ids (list[str] | Unset):
        error_code (str | Unset):
        error_message (str | Unset):
        usage (InvocationUsage | Unset):
        retry_count (int | Unset):
        state_version (str | Unset):
        started_at (datetime.datetime | Unset):
        finished_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        execution_id (str | Unset): Opaque execution correlation ID. Callers must not infer the internal
             Task/Run representation from this value.
        deadline_at (datetime.datetime | Unset): Absolute wall-clock deadline captured from the admitted immutable
            revision.
        edge_resource_handle_ids (list[str] | Unset):
        required_runtime_host_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    deployment_id: str | Unset = UNSET
    deployment_revision_id: str | Unset = UNSET
    deployment_revision: int | Unset = UNSET
    integration_client_id: str | Unset = UNSET
    actor_identity_id: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    external_subject_hash: str | Unset = UNSET
    input_: InvocationInput | Unset = UNSET
    input_artifact_ids: list[str] | Unset = UNSET
    execution_snapshot: InvocationExecutionSnapshot | Unset = UNSET
    status: str | Unset = UNSET
    progress: InvocationProgress | Unset = UNSET
    output: InvocationOutput | Unset = UNSET
    output_artifact_ids: list[str] | Unset = UNSET
    error_code: str | Unset = UNSET
    error_message: str | Unset = UNSET
    usage: InvocationUsage | Unset = UNSET
    retry_count: int | Unset = UNSET
    state_version: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    execution_id: str | Unset = UNSET
    deadline_at: datetime.datetime | Unset = UNSET
    edge_resource_handle_ids: list[str] | Unset = UNSET
    required_runtime_host_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        deployment_id = self.deployment_id

        deployment_revision_id = self.deployment_revision_id

        deployment_revision = self.deployment_revision

        integration_client_id = self.integration_client_id

        actor_identity_id = self.actor_identity_id

        idempotency_key = self.idempotency_key

        external_subject_hash = self.external_subject_hash

        input_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = self.input_.to_dict()

        input_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.input_artifact_ids, Unset):
            input_artifact_ids = self.input_artifact_ids

        execution_snapshot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution_snapshot, Unset):
            execution_snapshot = self.execution_snapshot.to_dict()

        status = self.status

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        output: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output, Unset):
            output = self.output.to_dict()

        output_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.output_artifact_ids, Unset):
            output_artifact_ids = self.output_artifact_ids

        error_code = self.error_code

        error_message = self.error_message

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        retry_count = self.retry_count

        state_version = self.state_version

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        execution_id = self.execution_id

        deadline_at: str | Unset = UNSET
        if not isinstance(self.deadline_at, Unset):
            deadline_at = self.deadline_at.isoformat()

        edge_resource_handle_ids: list[str] | Unset = UNSET
        if not isinstance(self.edge_resource_handle_ids, Unset):
            edge_resource_handle_ids = self.edge_resource_handle_ids

        required_runtime_host_id = self.required_runtime_host_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if deployment_id is not UNSET:
            field_dict["deployment_id"] = deployment_id
        if deployment_revision_id is not UNSET:
            field_dict["deployment_revision_id"] = deployment_revision_id
        if deployment_revision is not UNSET:
            field_dict["deployment_revision"] = deployment_revision
        if integration_client_id is not UNSET:
            field_dict["integration_client_id"] = integration_client_id
        if actor_identity_id is not UNSET:
            field_dict["actor_identity_id"] = actor_identity_id
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if external_subject_hash is not UNSET:
            field_dict["external_subject_hash"] = external_subject_hash
        if input_ is not UNSET:
            field_dict["input"] = input_
        if input_artifact_ids is not UNSET:
            field_dict["input_artifact_ids"] = input_artifact_ids
        if execution_snapshot is not UNSET:
            field_dict["execution_snapshot"] = execution_snapshot
        if status is not UNSET:
            field_dict["status"] = status
        if progress is not UNSET:
            field_dict["progress"] = progress
        if output is not UNSET:
            field_dict["output"] = output
        if output_artifact_ids is not UNSET:
            field_dict["output_artifact_ids"] = output_artifact_ids
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if usage is not UNSET:
            field_dict["usage"] = usage
        if retry_count is not UNSET:
            field_dict["retry_count"] = retry_count
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if execution_id is not UNSET:
            field_dict["execution_id"] = execution_id
        if deadline_at is not UNSET:
            field_dict["deadline_at"] = deadline_at
        if edge_resource_handle_ids is not UNSET:
            field_dict["edge_resource_handle_ids"] = edge_resource_handle_ids
        if required_runtime_host_id is not UNSET:
            field_dict["required_runtime_host_id"] = required_runtime_host_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invocation_execution_snapshot import InvocationExecutionSnapshot
        from ..models.invocation_input import InvocationInput
        from ..models.invocation_output import InvocationOutput
        from ..models.invocation_progress import InvocationProgress
        from ..models.invocation_usage import InvocationUsage

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        deployment_id = d.pop("deployment_id", UNSET)

        deployment_revision_id = d.pop("deployment_revision_id", UNSET)

        deployment_revision = d.pop("deployment_revision", UNSET)

        integration_client_id = d.pop("integration_client_id", UNSET)

        actor_identity_id = d.pop("actor_identity_id", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        external_subject_hash = d.pop("external_subject_hash", UNSET)

        _input_ = d.pop("input", UNSET)
        input_: InvocationInput | Unset
        if isinstance(_input_, Unset):
            input_ = UNSET
        else:
            input_ = InvocationInput.from_dict(_input_)

        input_artifact_ids = cast(list[str], d.pop("input_artifact_ids", UNSET))

        _execution_snapshot = d.pop("execution_snapshot", UNSET)
        execution_snapshot: InvocationExecutionSnapshot | Unset
        if isinstance(_execution_snapshot, Unset):
            execution_snapshot = UNSET
        else:
            execution_snapshot = InvocationExecutionSnapshot.from_dict(
                _execution_snapshot
            )

        status = d.pop("status", UNSET)

        _progress = d.pop("progress", UNSET)
        progress: InvocationProgress | Unset
        if isinstance(_progress, Unset):
            progress = UNSET
        else:
            progress = InvocationProgress.from_dict(_progress)

        _output = d.pop("output", UNSET)
        output: InvocationOutput | Unset
        if isinstance(_output, Unset):
            output = UNSET
        else:
            output = InvocationOutput.from_dict(_output)

        output_artifact_ids = cast(list[str], d.pop("output_artifact_ids", UNSET))

        error_code = d.pop("error_code", UNSET)

        error_message = d.pop("error_message", UNSET)

        _usage = d.pop("usage", UNSET)
        usage: InvocationUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = InvocationUsage.from_dict(_usage)

        retry_count = d.pop("retry_count", UNSET)

        state_version = d.pop("state_version", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)

        _finished_at = d.pop("finished_at", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = isoparse(_finished_at)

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

        execution_id = d.pop("execution_id", UNSET)

        _deadline_at = d.pop("deadline_at", UNSET)
        deadline_at: datetime.datetime | Unset
        if isinstance(_deadline_at, Unset):
            deadline_at = UNSET
        else:
            deadline_at = isoparse(_deadline_at)

        edge_resource_handle_ids = cast(
            list[str], d.pop("edge_resource_handle_ids", UNSET)
        )

        required_runtime_host_id = d.pop("required_runtime_host_id", UNSET)

        invocation = cls(
            id=id,
            tenant_id=tenant_id,
            deployment_id=deployment_id,
            deployment_revision_id=deployment_revision_id,
            deployment_revision=deployment_revision,
            integration_client_id=integration_client_id,
            actor_identity_id=actor_identity_id,
            idempotency_key=idempotency_key,
            external_subject_hash=external_subject_hash,
            input_=input_,
            input_artifact_ids=input_artifact_ids,
            execution_snapshot=execution_snapshot,
            status=status,
            progress=progress,
            output=output,
            output_artifact_ids=output_artifact_ids,
            error_code=error_code,
            error_message=error_message,
            usage=usage,
            retry_count=retry_count,
            state_version=state_version,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
            execution_id=execution_id,
            deadline_at=deadline_at,
            edge_resource_handle_ids=edge_resource_handle_ids,
            required_runtime_host_id=required_runtime_host_id,
        )

        invocation.additional_properties = d
        return invocation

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
