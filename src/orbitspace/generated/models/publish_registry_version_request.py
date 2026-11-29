from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.publish_registry_version_request_content import (
        PublishRegistryVersionRequestContent,
    )
    from ..models.registry_provenance import RegistryProvenance
    from ..models.registry_signature import RegistrySignature


T = TypeVar("T", bound="PublishRegistryVersionRequest")


@_attrs_define
class PublishRegistryVersionRequest:
    """
    Attributes:
        registry_resource_id (str | Unset):
        version (str | Unset):
        schema_version (str | Unset):
        content (PublishRegistryVersionRequestContent | Unset):
        license_expression (str | Unset):
        compatibility (list[str] | Unset):
        provenance (RegistryProvenance | Unset):
        signature (RegistrySignature | Unset):
    """

    registry_resource_id: str | Unset = UNSET
    version: str | Unset = UNSET
    schema_version: str | Unset = UNSET
    content: PublishRegistryVersionRequestContent | Unset = UNSET
    license_expression: str | Unset = UNSET
    compatibility: list[str] | Unset = UNSET
    provenance: RegistryProvenance | Unset = UNSET
    signature: RegistrySignature | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        registry_resource_id = self.registry_resource_id

        version = self.version

        schema_version = self.schema_version

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        license_expression = self.license_expression

        compatibility: list[str] | Unset = UNSET
        if not isinstance(self.compatibility, Unset):
            compatibility = self.compatibility

        provenance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provenance, Unset):
            provenance = self.provenance.to_dict()

        signature: dict[str, Any] | Unset = UNSET
        if not isinstance(self.signature, Unset):
            signature = self.signature.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if version is not UNSET:
            field_dict["version"] = version
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if content is not UNSET:
            field_dict["content"] = content
        if license_expression is not UNSET:
            field_dict["license_expression"] = license_expression
        if compatibility is not UNSET:
            field_dict["compatibility"] = compatibility
        if provenance is not UNSET:
            field_dict["provenance"] = provenance
        if signature is not UNSET:
            field_dict["signature"] = signature

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.publish_registry_version_request_content import (
            PublishRegistryVersionRequestContent,
        )
        from ..models.registry_provenance import RegistryProvenance
        from ..models.registry_signature import RegistrySignature

        d = dict(src_dict)
        registry_resource_id = d.pop("registry_resource_id", UNSET)

        version = d.pop("version", UNSET)

        schema_version = d.pop("schema_version", UNSET)

        _content = d.pop("content", UNSET)
        content: PublishRegistryVersionRequestContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = PublishRegistryVersionRequestContent.from_dict(_content)

        license_expression = d.pop("license_expression", UNSET)

        compatibility = cast(list[str], d.pop("compatibility", UNSET))

        _provenance = d.pop("provenance", UNSET)
        provenance: RegistryProvenance | Unset
        if isinstance(_provenance, Unset):
            provenance = UNSET
        else:
            provenance = RegistryProvenance.from_dict(_provenance)

        _signature = d.pop("signature", UNSET)
        signature: RegistrySignature | Unset
        if isinstance(_signature, Unset):
            signature = UNSET
        else:
            signature = RegistrySignature.from_dict(_signature)

        publish_registry_version_request = cls(
            registry_resource_id=registry_resource_id,
            version=version,
            schema_version=schema_version,
            content=content,
            license_expression=license_expression,
            compatibility=compatibility,
            provenance=provenance,
            signature=signature,
        )

        publish_registry_version_request.additional_properties = d
        return publish_registry_version_request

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
