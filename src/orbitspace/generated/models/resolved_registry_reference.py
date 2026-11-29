from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.registry_provenance import RegistryProvenance
    from ..models.registry_signature import RegistrySignature
    from ..models.resolved_registry_reference_content import (
        ResolvedRegistryReferenceContent,
    )


T = TypeVar("T", bound="ResolvedRegistryReference")


@_attrs_define
class ResolvedRegistryReference:
    """
    Attributes:
        reference (str | Unset):
        resolved_reference (str | Unset):
        registry_resource_id (str | Unset):
        registry_version_id (str | Unset):
        scope (str | Unset):
        kind (str | Unset):
        name (str | Unset):
        version (str | Unset):
        content_digest (str | Unset):
        envelope_digest (str | Unset):
        verification_status (str | Unset):
        content (ResolvedRegistryReferenceContent | Unset):
        license_expression (str | Unset):
        compatibility (list[str] | Unset):
        provenance (RegistryProvenance | Unset):
        schema_version (str | Unset):
        signature (RegistrySignature | Unset):
        policy_scope_id (str | Unset):
    """

    reference: str | Unset = UNSET
    resolved_reference: str | Unset = UNSET
    registry_resource_id: str | Unset = UNSET
    registry_version_id: str | Unset = UNSET
    scope: str | Unset = UNSET
    kind: str | Unset = UNSET
    name: str | Unset = UNSET
    version: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    envelope_digest: str | Unset = UNSET
    verification_status: str | Unset = UNSET
    content: ResolvedRegistryReferenceContent | Unset = UNSET
    license_expression: str | Unset = UNSET
    compatibility: list[str] | Unset = UNSET
    provenance: RegistryProvenance | Unset = UNSET
    schema_version: str | Unset = UNSET
    signature: RegistrySignature | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        resolved_reference = self.resolved_reference

        registry_resource_id = self.registry_resource_id

        registry_version_id = self.registry_version_id

        scope = self.scope

        kind = self.kind

        name = self.name

        version = self.version

        content_digest = self.content_digest

        envelope_digest = self.envelope_digest

        verification_status = self.verification_status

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

        schema_version = self.schema_version

        signature: dict[str, Any] | Unset = UNSET
        if not isinstance(self.signature, Unset):
            signature = self.signature.to_dict()

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reference is not UNSET:
            field_dict["reference"] = reference
        if resolved_reference is not UNSET:
            field_dict["resolved_reference"] = resolved_reference
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if registry_version_id is not UNSET:
            field_dict["registry_version_id"] = registry_version_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if envelope_digest is not UNSET:
            field_dict["envelope_digest"] = envelope_digest
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status
        if content is not UNSET:
            field_dict["content"] = content
        if license_expression is not UNSET:
            field_dict["license_expression"] = license_expression
        if compatibility is not UNSET:
            field_dict["compatibility"] = compatibility
        if provenance is not UNSET:
            field_dict["provenance"] = provenance
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if signature is not UNSET:
            field_dict["signature"] = signature
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.registry_provenance import RegistryProvenance
        from ..models.registry_signature import RegistrySignature
        from ..models.resolved_registry_reference_content import (
            ResolvedRegistryReferenceContent,
        )

        d = dict(src_dict)
        reference = d.pop("reference", UNSET)

        resolved_reference = d.pop("resolved_reference", UNSET)

        registry_resource_id = d.pop("registry_resource_id", UNSET)

        registry_version_id = d.pop("registry_version_id", UNSET)

        scope = d.pop("scope", UNSET)

        kind = d.pop("kind", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        envelope_digest = d.pop("envelope_digest", UNSET)

        verification_status = d.pop("verification_status", UNSET)

        _content = d.pop("content", UNSET)
        content: ResolvedRegistryReferenceContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = ResolvedRegistryReferenceContent.from_dict(_content)

        license_expression = d.pop("license_expression", UNSET)

        compatibility = cast(list[str], d.pop("compatibility", UNSET))

        _provenance = d.pop("provenance", UNSET)
        provenance: RegistryProvenance | Unset
        if isinstance(_provenance, Unset):
            provenance = UNSET
        else:
            provenance = RegistryProvenance.from_dict(_provenance)

        schema_version = d.pop("schema_version", UNSET)

        _signature = d.pop("signature", UNSET)
        signature: RegistrySignature | Unset
        if isinstance(_signature, Unset):
            signature = UNSET
        else:
            signature = RegistrySignature.from_dict(_signature)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        resolved_registry_reference = cls(
            reference=reference,
            resolved_reference=resolved_reference,
            registry_resource_id=registry_resource_id,
            registry_version_id=registry_version_id,
            scope=scope,
            kind=kind,
            name=name,
            version=version,
            content_digest=content_digest,
            envelope_digest=envelope_digest,
            verification_status=verification_status,
            content=content,
            license_expression=license_expression,
            compatibility=compatibility,
            provenance=provenance,
            schema_version=schema_version,
            signature=signature,
            policy_scope_id=policy_scope_id,
        )

        resolved_registry_reference.additional_properties = d
        return resolved_registry_reference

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
