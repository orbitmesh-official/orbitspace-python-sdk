from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.registry_provenance import RegistryProvenance
    from ..models.registry_signature import RegistrySignature
    from ..models.registry_version_content import RegistryVersionContent


T = TypeVar("T", bound="RegistryVersion")


@_attrs_define
class RegistryVersion:
    """
    Attributes:
        id (str | Unset):
        tenant_id (str | Unset):
        registry_resource_id (str | Unset):
        scope (str | Unset):
        kind (str | Unset):
        version (str | Unset):
        schema_version (str | Unset):
        content_digest (str | Unset):
        envelope_digest (str | Unset):
        content (RegistryVersionContent | Unset):
        license_expression (str | Unset):
        compatibility (list[str] | Unset):
        provenance (RegistryProvenance | Unset):
        signature (RegistrySignature | Unset):
        verification_status (str | Unset):
        created_at (datetime.datetime | Unset):
        policy_scope_id (str | Unset):
    """

    id: str | Unset = UNSET
    tenant_id: str | Unset = UNSET
    registry_resource_id: str | Unset = UNSET
    scope: str | Unset = UNSET
    kind: str | Unset = UNSET
    version: str | Unset = UNSET
    schema_version: str | Unset = UNSET
    content_digest: str | Unset = UNSET
    envelope_digest: str | Unset = UNSET
    content: RegistryVersionContent | Unset = UNSET
    license_expression: str | Unset = UNSET
    compatibility: list[str] | Unset = UNSET
    provenance: RegistryProvenance | Unset = UNSET
    signature: RegistrySignature | Unset = UNSET
    verification_status: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    policy_scope_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        tenant_id = self.tenant_id

        registry_resource_id = self.registry_resource_id

        scope = self.scope

        kind = self.kind

        version = self.version

        schema_version = self.schema_version

        content_digest = self.content_digest

        envelope_digest = self.envelope_digest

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

        verification_status = self.verification_status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        policy_scope_id = self.policy_scope_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if registry_resource_id is not UNSET:
            field_dict["registry_resource_id"] = registry_resource_id
        if scope is not UNSET:
            field_dict["scope"] = scope
        if kind is not UNSET:
            field_dict["kind"] = kind
        if version is not UNSET:
            field_dict["version"] = version
        if schema_version is not UNSET:
            field_dict["schema_version"] = schema_version
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest
        if envelope_digest is not UNSET:
            field_dict["envelope_digest"] = envelope_digest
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
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if policy_scope_id is not UNSET:
            field_dict["policy_scope_id"] = policy_scope_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.registry_provenance import RegistryProvenance
        from ..models.registry_signature import RegistrySignature
        from ..models.registry_version_content import RegistryVersionContent

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        tenant_id = d.pop("tenant_id", UNSET)

        registry_resource_id = d.pop("registry_resource_id", UNSET)

        scope = d.pop("scope", UNSET)

        kind = d.pop("kind", UNSET)

        version = d.pop("version", UNSET)

        schema_version = d.pop("schema_version", UNSET)

        content_digest = d.pop("content_digest", UNSET)

        envelope_digest = d.pop("envelope_digest", UNSET)

        _content = d.pop("content", UNSET)
        content: RegistryVersionContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = RegistryVersionContent.from_dict(_content)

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

        verification_status = d.pop("verification_status", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        policy_scope_id = d.pop("policy_scope_id", UNSET)

        registry_version = cls(
            id=id,
            tenant_id=tenant_id,
            registry_resource_id=registry_resource_id,
            scope=scope,
            kind=kind,
            version=version,
            schema_version=schema_version,
            content_digest=content_digest,
            envelope_digest=envelope_digest,
            content=content,
            license_expression=license_expression,
            compatibility=compatibility,
            provenance=provenance,
            signature=signature,
            verification_status=verification_status,
            created_at=created_at,
            policy_scope_id=policy_scope_id,
        )

        registry_version.additional_properties = d
        return registry_version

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
