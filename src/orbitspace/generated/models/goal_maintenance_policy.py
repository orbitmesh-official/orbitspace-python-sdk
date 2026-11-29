from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.goal_maintenance_policy_configuration import (
        GoalMaintenancePolicyConfiguration,
    )
    from ..models.goal_maintenance_preauthorization import (
        GoalMaintenancePreauthorization,
    )


T = TypeVar("T", bound="GoalMaintenancePolicy")


@_attrs_define
class GoalMaintenancePolicy:
    """Immutable authorization envelope for a governed maintenance Goal. This
    narrows existing tenant, Workspace, Environment and Tool authorization; it
    never grants new authority.

       Attributes:
           schema_version (str | Unset):
           permitted_tool_bindings (list[str] | Unset):
           approval_required_tool_bindings (list[str] | Unset):
           repository_binding_ids (list[str] | Unset):
           deployment_keys (list[str] | Unset):
           observation_artifact_ids (list[str] | Unset):
           required_evidence_kinds (list[str] | Unset):
           configuration (GoalMaintenancePolicyConfiguration | Unset):
           preauthorization (GoalMaintenancePreauthorization | Unset): Caller-declared development authority, frozen with
               the Goal. This is not a
                model hint or a human decision for a later Tool Call. Production targets and
                security-boundary operations cannot be preauthorized through this message.
    """

    schema_version: str | Unset = UNSET
    permitted_tool_bindings: list[str] | Unset = UNSET
    approval_required_tool_bindings: list[str] | Unset = UNSET
    repository_binding_ids: list[str] | Unset = UNSET
    deployment_keys: list[str] | Unset = UNSET
    observation_artifact_ids: list[str] | Unset = UNSET
    required_evidence_kinds: list[str] | Unset = UNSET
    configuration: GoalMaintenancePolicyConfiguration | Unset = UNSET
    preauthorization: GoalMaintenancePreauthorization | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        permitted_tool_bindings: list[str] | Unset = UNSET
        if not isinstance(self.permitted_tool_bindings, Unset):
            permitted_tool_bindings = self.permitted_tool_bindings

        approval_required_tool_bindings: list[str] | Unset = UNSET
        if not isinstance(self.approval_required_tool_bindings, Unset):
            approval_required_tool_bindings = self.approval_required_tool_bindings

        repository_binding_ids: list[str] | Unset = UNSET
        if not isinstance(self.repository_binding_ids, Unset):
            repository_binding_ids = self.repository_binding_ids

        deployment_keys: list[str] | Unset = UNSET
        if not isinstance(self.deployment_keys, Unset):
            deployment_keys = self.deployment_keys

        observation_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.observation_artifact_ids, Unset):
            observation_artifact_ids = self.observation_artifact_ids

        required_evidence_kinds: list[str] | Unset = UNSET
        if not isinstance(self.required_evidence_kinds, Unset):
            required_evidence_kinds = self.required_evidence_kinds

        configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration, Unset):
            configuration = self.configuration.to_dict()

        preauthorization: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preauthorization, Unset):
            preauthorization = self.preauthorization.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if permitted_tool_bindings is not UNSET:
            field_dict["permitted_tool_bindings"] = permitted_tool_bindings
        if approval_required_tool_bindings is not UNSET:
            field_dict["approval_required_tool_bindings"] = (
                approval_required_tool_bindings
            )
        if repository_binding_ids is not UNSET:
            field_dict["repository_binding_ids"] = repository_binding_ids
        if deployment_keys is not UNSET:
            field_dict["deployment_keys"] = deployment_keys
        if observation_artifact_ids is not UNSET:
            field_dict["observation_artifact_ids"] = observation_artifact_ids
        if required_evidence_kinds is not UNSET:
            field_dict["required_evidence_kinds"] = required_evidence_kinds
        if configuration is not UNSET:
            field_dict["configuration"] = configuration
        if preauthorization is not UNSET:
            field_dict["preauthorization"] = preauthorization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_maintenance_policy_configuration import (
            GoalMaintenancePolicyConfiguration,
        )
        from ..models.goal_maintenance_preauthorization import (
            GoalMaintenancePreauthorization,
        )

        d = dict(src_dict)
        schema_version = d.pop("schema_version", UNSET)

        permitted_tool_bindings = cast(
            list[str], d.pop("permitted_tool_bindings", UNSET)
        )

        approval_required_tool_bindings = cast(
            list[str], d.pop("approval_required_tool_bindings", UNSET)
        )

        repository_binding_ids = cast(list[str], d.pop("repository_binding_ids", UNSET))

        deployment_keys = cast(list[str], d.pop("deployment_keys", UNSET))

        observation_artifact_ids = cast(
            list[str], d.pop("observation_artifact_ids", UNSET)
        )

        required_evidence_kinds = cast(
            list[str], d.pop("required_evidence_kinds", UNSET)
        )

        _configuration = d.pop("configuration", UNSET)
        configuration: GoalMaintenancePolicyConfiguration | Unset
        if isinstance(_configuration, Unset):
            configuration = UNSET
        else:
            configuration = GoalMaintenancePolicyConfiguration.from_dict(_configuration)

        _preauthorization = d.pop("preauthorization", UNSET)
        preauthorization: GoalMaintenancePreauthorization | Unset
        if isinstance(_preauthorization, Unset):
            preauthorization = UNSET
        else:
            preauthorization = GoalMaintenancePreauthorization.from_dict(
                _preauthorization
            )

        goal_maintenance_policy = cls(
            schema_version=schema_version,
            permitted_tool_bindings=permitted_tool_bindings,
            approval_required_tool_bindings=approval_required_tool_bindings,
            repository_binding_ids=repository_binding_ids,
            deployment_keys=deployment_keys,
            observation_artifact_ids=observation_artifact_ids,
            required_evidence_kinds=required_evidence_kinds,
            configuration=configuration,
            preauthorization=preauthorization,
        )

        goal_maintenance_policy.additional_properties = d
        return goal_maintenance_policy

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
