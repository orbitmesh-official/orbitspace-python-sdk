from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_manifest import EnvironmentManifest


T = TypeVar("T", bound="CreateEnvironmentVersionRequest")


@_attrs_define
class CreateEnvironmentVersionRequest:
    """
    Attributes:
        agent_environment_id (str | Unset):
        version (str | Unset):
        manifest (EnvironmentManifest | Unset):
        manifest_yaml (str | Unset): Raw orbitspace.dev/v1alpha1 YAML or JSON manifest. Console delivery imports
             use this field so the original protocol file can be validated server-side.
    """

    agent_environment_id: str | Unset = UNSET
    version: str | Unset = UNSET
    manifest: EnvironmentManifest | Unset = UNSET
    manifest_yaml: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_environment_id = self.agent_environment_id

        version = self.version

        manifest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manifest, Unset):
            manifest = self.manifest.to_dict()

        manifest_yaml = self.manifest_yaml

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_environment_id is not UNSET:
            field_dict["agent_environment_id"] = agent_environment_id
        if version is not UNSET:
            field_dict["version"] = version
        if manifest is not UNSET:
            field_dict["manifest"] = manifest
        if manifest_yaml is not UNSET:
            field_dict["manifest_yaml"] = manifest_yaml

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_manifest import EnvironmentManifest

        d = dict(src_dict)
        agent_environment_id = d.pop("agent_environment_id", UNSET)

        version = d.pop("version", UNSET)

        _manifest = d.pop("manifest", UNSET)
        manifest: EnvironmentManifest | Unset
        if isinstance(_manifest, Unset):
            manifest = UNSET
        else:
            manifest = EnvironmentManifest.from_dict(_manifest)

        manifest_yaml = d.pop("manifest_yaml", UNSET)

        create_environment_version_request = cls(
            agent_environment_id=agent_environment_id,
            version=version,
            manifest=manifest,
            manifest_yaml=manifest_yaml,
        )

        create_environment_version_request.additional_properties = d
        return create_environment_version_request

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
