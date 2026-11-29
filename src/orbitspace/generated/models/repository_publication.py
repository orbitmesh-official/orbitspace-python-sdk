from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_publication_result import RepositoryPublicationResult


T = TypeVar("T", bound="RepositoryPublication")


@_attrs_define
class RepositoryPublication:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        policy_scope_id (str | Unset):
        workspace_id (str | Unset):
        repository_id (str | Unset):
        binding_id (str | Unset):
        task_id (str | Unset):
        run_id (str | Unset):
        tool_call_id (str | Unset):
        runtime_host_id (str | Unset):
        kind (str | Unset):
        status (str | Unset):
        idempotency_key (str | Unset):
        request_hash (str | Unset):
        base_commit (str | Unset):
        head_commit (str | Unset):
        destination_ref (str | Unset):
        expected_remote_commit (str | Unset):
        provider_resource_id (str | Unset):
        provider_url (str | Unset):
        result (RepositoryPublicationResult | Unset):
        error_code (str | Unset):
        error_message (str | Unset):
        approval_id (str | Unset):
        created_by (str | Unset):
        completed_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        repository_grant_id (str | Unset):
        grant_state_version (str | Unset):
        binding_state_version (str | Unset):
        source_ref (str | Unset):
        goal_id (str | Unset):
        release_id (str | Unset):
        related_publication_id (str | Unset):
        state_version (str | Unset):
        maintenance_attempts (int | Unset):
        next_attempt_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    repository_id: str | Unset = UNSET
    binding_id: str | Unset = UNSET
    task_id: str | Unset = UNSET
    run_id: str | Unset = UNSET
    tool_call_id: str | Unset = UNSET
    runtime_host_id: str | Unset = UNSET
    kind: str | Unset = UNSET
    status: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    request_hash: str | Unset = UNSET
    base_commit: str | Unset = UNSET
    head_commit: str | Unset = UNSET
    destination_ref: str | Unset = UNSET
    expected_remote_commit: str | Unset = UNSET
    provider_resource_id: str | Unset = UNSET
    provider_url: str | Unset = UNSET
    result: RepositoryPublicationResult | Unset = UNSET
    error_code: str | Unset = UNSET
    error_message: str | Unset = UNSET
    approval_id: str | Unset = UNSET
    created_by: str | Unset = UNSET
    completed_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    repository_grant_id: str | Unset = UNSET
    grant_state_version: str | Unset = UNSET
    binding_state_version: str | Unset = UNSET
    source_ref: str | Unset = UNSET
    goal_id: str | Unset = UNSET
    release_id: str | Unset = UNSET
    related_publication_id: str | Unset = UNSET
    state_version: str | Unset = UNSET
    maintenance_attempts: int | Unset = UNSET
    next_attempt_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        policy_scope_id = self.policy_scope_id

        workspace_id = self.workspace_id

        repository_id = self.repository_id

        binding_id = self.binding_id

        task_id = self.task_id

        run_id = self.run_id

        tool_call_id = self.tool_call_id

        runtime_host_id = self.runtime_host_id

        kind = self.kind

        status = self.status

        idempotency_key = self.idempotency_key

        request_hash = self.request_hash

        base_commit = self.base_commit

        head_commit = self.head_commit

        destination_ref = self.destination_ref

        expected_remote_commit = self.expected_remote_commit

        provider_resource_id = self.provider_resource_id

        provider_url = self.provider_url

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        error_code = self.error_code

        error_message = self.error_message

        approval_id = self.approval_id

        created_by = self.created_by

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        repository_grant_id = self.repository_grant_id

        grant_state_version = self.grant_state_version

        binding_state_version = self.binding_state_version

        source_ref = self.source_ref

        goal_id = self.goal_id

        release_id = self.release_id

        related_publication_id = self.related_publication_id

        state_version = self.state_version

        maintenance_attempts = self.maintenance_attempts

        next_attempt_at: str | Unset = UNSET
        if not isinstance(self.next_attempt_at, Unset):
            next_attempt_at = self.next_attempt_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if binding_id is not UNSET:
            field_dict["binding_id"] = binding_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if tool_call_id is not UNSET:
            field_dict["tool_call_id"] = tool_call_id
        if runtime_host_id is not UNSET:
            field_dict["runtime_host_id"] = runtime_host_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if status is not UNSET:
            field_dict["status"] = status
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if request_hash is not UNSET:
            field_dict["request_hash"] = request_hash
        if base_commit is not UNSET:
            field_dict["base_commit"] = base_commit
        if head_commit is not UNSET:
            field_dict["head_commit"] = head_commit
        if destination_ref is not UNSET:
            field_dict["destination_ref"] = destination_ref
        if expected_remote_commit is not UNSET:
            field_dict["expected_remote_commit"] = expected_remote_commit
        if provider_resource_id is not UNSET:
            field_dict["provider_resource_id"] = provider_resource_id
        if provider_url is not UNSET:
            field_dict["provider_url"] = provider_url
        if result is not UNSET:
            field_dict["result"] = result
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if approval_id is not UNSET:
            field_dict["approval_id"] = approval_id
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if repository_grant_id is not UNSET:
            field_dict["repository_grant_id"] = repository_grant_id
        if grant_state_version is not UNSET:
            field_dict["grant_state_version"] = grant_state_version
        if binding_state_version is not UNSET:
            field_dict["binding_state_version"] = binding_state_version
        if source_ref is not UNSET:
            field_dict["source_ref"] = source_ref
        if goal_id is not UNSET:
            field_dict["goal_id"] = goal_id
        if release_id is not UNSET:
            field_dict["release_id"] = release_id
        if related_publication_id is not UNSET:
            field_dict["related_publication_id"] = related_publication_id
        if state_version is not UNSET:
            field_dict["state_version"] = state_version
        if maintenance_attempts is not UNSET:
            field_dict["maintenance_attempts"] = maintenance_attempts
        if next_attempt_at is not UNSET:
            field_dict["next_attempt_at"] = next_attempt_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_publication_result import RepositoryPublicationResult

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        repository_id = d.pop("repository_id", UNSET)

        binding_id = d.pop("binding_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        run_id = d.pop("run_id", UNSET)

        tool_call_id = d.pop("tool_call_id", UNSET)

        runtime_host_id = d.pop("runtime_host_id", UNSET)

        kind = d.pop("kind", UNSET)

        status = d.pop("status", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        request_hash = d.pop("request_hash", UNSET)

        base_commit = d.pop("base_commit", UNSET)

        head_commit = d.pop("head_commit", UNSET)

        destination_ref = d.pop("destination_ref", UNSET)

        expected_remote_commit = d.pop("expected_remote_commit", UNSET)

        provider_resource_id = d.pop("provider_resource_id", UNSET)

        provider_url = d.pop("provider_url", UNSET)

        _result = d.pop("result", UNSET)
        result: RepositoryPublicationResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = RepositoryPublicationResult.from_dict(_result)

        error_code = d.pop("error_code", UNSET)

        error_message = d.pop("error_message", UNSET)

        approval_id = d.pop("approval_id", UNSET)

        created_by = d.pop("created_by", UNSET)

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = isoparse(_completed_at)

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

        repository_grant_id = d.pop("repository_grant_id", UNSET)

        grant_state_version = d.pop("grant_state_version", UNSET)

        binding_state_version = d.pop("binding_state_version", UNSET)

        source_ref = d.pop("source_ref", UNSET)

        goal_id = d.pop("goal_id", UNSET)

        release_id = d.pop("release_id", UNSET)

        related_publication_id = d.pop("related_publication_id", UNSET)

        state_version = d.pop("state_version", UNSET)

        maintenance_attempts = d.pop("maintenance_attempts", UNSET)

        _next_attempt_at = d.pop("next_attempt_at", UNSET)
        next_attempt_at: datetime.datetime | Unset
        if isinstance(_next_attempt_at, Unset):
            next_attempt_at = UNSET
        else:
            next_attempt_at = isoparse(_next_attempt_at)

        repository_publication = cls(
            id=id,
            tenant_id=tenant_id,
            policy_scope_id=policy_scope_id,
            workspace_id=workspace_id,
            repository_id=repository_id,
            binding_id=binding_id,
            task_id=task_id,
            run_id=run_id,
            tool_call_id=tool_call_id,
            runtime_host_id=runtime_host_id,
            kind=kind,
            status=status,
            idempotency_key=idempotency_key,
            request_hash=request_hash,
            base_commit=base_commit,
            head_commit=head_commit,
            destination_ref=destination_ref,
            expected_remote_commit=expected_remote_commit,
            provider_resource_id=provider_resource_id,
            provider_url=provider_url,
            result=result,
            error_code=error_code,
            error_message=error_message,
            approval_id=approval_id,
            created_by=created_by,
            completed_at=completed_at,
            created_at=created_at,
            updated_at=updated_at,
            repository_grant_id=repository_grant_id,
            grant_state_version=grant_state_version,
            binding_state_version=binding_state_version,
            source_ref=source_ref,
            goal_id=goal_id,
            release_id=release_id,
            related_publication_id=related_publication_id,
            state_version=state_version,
            maintenance_attempts=maintenance_attempts,
            next_attempt_at=next_attempt_at,
        )

        repository_publication.additional_properties = d
        return repository_publication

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
