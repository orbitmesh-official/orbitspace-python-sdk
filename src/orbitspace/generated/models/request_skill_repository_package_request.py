from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RequestSkillRepositoryPackageRequest")


@_attrs_define
class RequestSkillRepositoryPackageRequest:
    """
    Attributes:
        workspace_id (str | Unset):
        workspace_agent_binding_id (str | Unset):
        repository_binding_id (str | Unset):
        commit (str | Unset):
        skill_path (str | Unset):
        name (str | Unset):
        version (str | Unset):
        license_expression (str | Unset):
        invocation_policy (str | Unset):
        idempotency_key (str | Unset):
    """

    workspace_id: str | Unset = UNSET
    workspace_agent_binding_id: str | Unset = UNSET
    repository_binding_id: str | Unset = UNSET
    commit: str | Unset = UNSET
    skill_path: str | Unset = UNSET
    name: str | Unset = UNSET
    version: str | Unset = UNSET
    license_expression: str | Unset = UNSET
    invocation_policy: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        workspace_agent_binding_id = self.workspace_agent_binding_id

        repository_binding_id = self.repository_binding_id

        commit = self.commit

        skill_path = self.skill_path

        name = self.name

        version = self.version

        license_expression = self.license_expression

        invocation_policy = self.invocation_policy

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if workspace_agent_binding_id is not UNSET:
            field_dict["workspace_agent_binding_id"] = workspace_agent_binding_id
        if repository_binding_id is not UNSET:
            field_dict["repository_binding_id"] = repository_binding_id
        if commit is not UNSET:
            field_dict["commit"] = commit
        if skill_path is not UNSET:
            field_dict["skill_path"] = skill_path
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version
        if license_expression is not UNSET:
            field_dict["license_expression"] = license_expression
        if invocation_policy is not UNSET:
            field_dict["invocation_policy"] = invocation_policy
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workspace_id = d.pop("workspace_id", UNSET)

        workspace_agent_binding_id = d.pop("workspace_agent_binding_id", UNSET)

        repository_binding_id = d.pop("repository_binding_id", UNSET)

        commit = d.pop("commit", UNSET)

        skill_path = d.pop("skill_path", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        license_expression = d.pop("license_expression", UNSET)

        invocation_policy = d.pop("invocation_policy", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        request_skill_repository_package_request = cls(
            workspace_id=workspace_id,
            workspace_agent_binding_id=workspace_agent_binding_id,
            repository_binding_id=repository_binding_id,
            commit=commit,
            skill_path=skill_path,
            name=name,
            version=version,
            license_expression=license_expression,
            invocation_policy=invocation_policy,
            idempotency_key=idempotency_key,
        )

        request_skill_repository_package_request.additional_properties = d
        return request_skill_repository_package_request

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
