from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_runtime_spec import EnvironmentRuntimeSpec
    from ..models.workspace_snapshot_policy import WorkspaceSnapshotPolicy


T = TypeVar("T", bound="EnvironmentManifest")


@_attrs_define
class EnvironmentManifest:
    """
    Attributes:
        api_version (str | Unset):
        domain (str | Unset):
        instructions (str | Unset):
        instructions_ref (str | Unset):
        knowledge_refs (list[str] | Unset):
        tool_bindings (list[str] | Unset):
        runtime (EnvironmentRuntimeSpec | Unset):
        capability_refs (list[str] | Unset):
        resource_types (list[str] | Unset):
        policy_profile_id (str | Unset):
        workflow_refs (list[str] | Unset):
        evaluator_refs (list[str] | Unset):
        workspace_snapshot (WorkspaceSnapshotPolicy | Unset):
        secret_refs (list[str] | Unset): Secret references this Environment may resolve while executing a Run.
             Values remain opaque; the manifest never contains secret material.
        skill_refs (list[str] | Unset): Exact immutable Skill references. Bodies/resources are loaded on demand.
    """

    api_version: str | Unset = UNSET
    domain: str | Unset = UNSET
    instructions: str | Unset = UNSET
    instructions_ref: str | Unset = UNSET
    knowledge_refs: list[str] | Unset = UNSET
    tool_bindings: list[str] | Unset = UNSET
    runtime: EnvironmentRuntimeSpec | Unset = UNSET
    capability_refs: list[str] | Unset = UNSET
    resource_types: list[str] | Unset = UNSET
    policy_profile_id: str | Unset = UNSET
    workflow_refs: list[str] | Unset = UNSET
    evaluator_refs: list[str] | Unset = UNSET
    workspace_snapshot: WorkspaceSnapshotPolicy | Unset = UNSET
    secret_refs: list[str] | Unset = UNSET
    skill_refs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_version = self.api_version

        domain = self.domain

        instructions = self.instructions

        instructions_ref = self.instructions_ref

        knowledge_refs: list[str] | Unset = UNSET
        if not isinstance(self.knowledge_refs, Unset):
            knowledge_refs = self.knowledge_refs

        tool_bindings: list[str] | Unset = UNSET
        if not isinstance(self.tool_bindings, Unset):
            tool_bindings = self.tool_bindings

        runtime: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runtime, Unset):
            runtime = self.runtime.to_dict()

        capability_refs: list[str] | Unset = UNSET
        if not isinstance(self.capability_refs, Unset):
            capability_refs = self.capability_refs

        resource_types: list[str] | Unset = UNSET
        if not isinstance(self.resource_types, Unset):
            resource_types = self.resource_types

        policy_profile_id = self.policy_profile_id

        workflow_refs: list[str] | Unset = UNSET
        if not isinstance(self.workflow_refs, Unset):
            workflow_refs = self.workflow_refs

        evaluator_refs: list[str] | Unset = UNSET
        if not isinstance(self.evaluator_refs, Unset):
            evaluator_refs = self.evaluator_refs

        workspace_snapshot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workspace_snapshot, Unset):
            workspace_snapshot = self.workspace_snapshot.to_dict()

        secret_refs: list[str] | Unset = UNSET
        if not isinstance(self.secret_refs, Unset):
            secret_refs = self.secret_refs

        skill_refs: list[str] | Unset = UNSET
        if not isinstance(self.skill_refs, Unset):
            skill_refs = self.skill_refs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_version is not UNSET:
            field_dict["api_version"] = api_version
        if domain is not UNSET:
            field_dict["domain"] = domain
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if instructions_ref is not UNSET:
            field_dict["instructions_ref"] = instructions_ref
        if knowledge_refs is not UNSET:
            field_dict["knowledge_refs"] = knowledge_refs
        if tool_bindings is not UNSET:
            field_dict["tool_bindings"] = tool_bindings
        if runtime is not UNSET:
            field_dict["runtime"] = runtime
        if capability_refs is not UNSET:
            field_dict["capability_refs"] = capability_refs
        if resource_types is not UNSET:
            field_dict["resource_types"] = resource_types
        if policy_profile_id is not UNSET:
            field_dict["policy_profile_id"] = policy_profile_id
        if workflow_refs is not UNSET:
            field_dict["workflow_refs"] = workflow_refs
        if evaluator_refs is not UNSET:
            field_dict["evaluator_refs"] = evaluator_refs
        if workspace_snapshot is not UNSET:
            field_dict["workspace_snapshot"] = workspace_snapshot
        if secret_refs is not UNSET:
            field_dict["secret_refs"] = secret_refs
        if skill_refs is not UNSET:
            field_dict["skill_refs"] = skill_refs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_runtime_spec import EnvironmentRuntimeSpec
        from ..models.workspace_snapshot_policy import WorkspaceSnapshotPolicy

        d = dict(src_dict)
        api_version = d.pop("api_version", UNSET)

        domain = d.pop("domain", UNSET)

        instructions = d.pop("instructions", UNSET)

        instructions_ref = d.pop("instructions_ref", UNSET)

        knowledge_refs = cast(list[str], d.pop("knowledge_refs", UNSET))

        tool_bindings = cast(list[str], d.pop("tool_bindings", UNSET))

        _runtime = d.pop("runtime", UNSET)
        runtime: EnvironmentRuntimeSpec | Unset
        if isinstance(_runtime, Unset):
            runtime = UNSET
        else:
            runtime = EnvironmentRuntimeSpec.from_dict(_runtime)

        capability_refs = cast(list[str], d.pop("capability_refs", UNSET))

        resource_types = cast(list[str], d.pop("resource_types", UNSET))

        policy_profile_id = d.pop("policy_profile_id", UNSET)

        workflow_refs = cast(list[str], d.pop("workflow_refs", UNSET))

        evaluator_refs = cast(list[str], d.pop("evaluator_refs", UNSET))

        _workspace_snapshot = d.pop("workspace_snapshot", UNSET)
        workspace_snapshot: WorkspaceSnapshotPolicy | Unset
        if isinstance(_workspace_snapshot, Unset):
            workspace_snapshot = UNSET
        else:
            workspace_snapshot = WorkspaceSnapshotPolicy.from_dict(_workspace_snapshot)

        secret_refs = cast(list[str], d.pop("secret_refs", UNSET))

        skill_refs = cast(list[str], d.pop("skill_refs", UNSET))

        environment_manifest = cls(
            api_version=api_version,
            domain=domain,
            instructions=instructions,
            instructions_ref=instructions_ref,
            knowledge_refs=knowledge_refs,
            tool_bindings=tool_bindings,
            runtime=runtime,
            capability_refs=capability_refs,
            resource_types=resource_types,
            policy_profile_id=policy_profile_id,
            workflow_refs=workflow_refs,
            evaluator_refs=evaluator_refs,
            workspace_snapshot=workspace_snapshot,
            secret_refs=secret_refs,
            skill_refs=skill_refs,
        )

        environment_manifest.additional_properties = d
        return environment_manifest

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
