from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegistryProvenance")


@_attrs_define
class RegistryProvenance:
    """
    Attributes:
        source_uri (str | Unset):
        revision (str | Unset):
        builder (str | Unset):
        built_at (datetime.datetime | Unset):
        material_digests (list[str] | Unset):
        sbom_digest (str | Unset):
    """

    source_uri: str | Unset = UNSET
    revision: str | Unset = UNSET
    builder: str | Unset = UNSET
    built_at: datetime.datetime | Unset = UNSET
    material_digests: list[str] | Unset = UNSET
    sbom_digest: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_uri = self.source_uri

        revision = self.revision

        builder = self.builder

        built_at: str | Unset = UNSET
        if not isinstance(self.built_at, Unset):
            built_at = self.built_at.isoformat()

        material_digests: list[str] | Unset = UNSET
        if not isinstance(self.material_digests, Unset):
            material_digests = self.material_digests

        sbom_digest = self.sbom_digest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_uri is not UNSET:
            field_dict["source_uri"] = source_uri
        if revision is not UNSET:
            field_dict["revision"] = revision
        if builder is not UNSET:
            field_dict["builder"] = builder
        if built_at is not UNSET:
            field_dict["built_at"] = built_at
        if material_digests is not UNSET:
            field_dict["material_digests"] = material_digests
        if sbom_digest is not UNSET:
            field_dict["sbom_digest"] = sbom_digest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_uri = d.pop("source_uri", UNSET)

        revision = d.pop("revision", UNSET)

        builder = d.pop("builder", UNSET)

        _built_at = d.pop("built_at", UNSET)
        built_at: datetime.datetime | Unset
        if isinstance(_built_at, Unset):
            built_at = UNSET
        else:
            built_at = isoparse(_built_at)

        material_digests = cast(list[str], d.pop("material_digests", UNSET))

        sbom_digest = d.pop("sbom_digest", UNSET)

        registry_provenance = cls(
            source_uri=source_uri,
            revision=revision,
            builder=builder,
            built_at=built_at,
            material_digests=material_digests,
            sbom_digest=sbom_digest,
        )

        registry_provenance.additional_properties = d
        return registry_provenance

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
