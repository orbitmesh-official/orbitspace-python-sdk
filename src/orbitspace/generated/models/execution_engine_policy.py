from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutionEnginePolicy")


@_attrs_define
class ExecutionEnginePolicy:
    """
    Attributes:
        revision (str | Unset):
        default_engine (str | Unset):
        enabled_engines (list[str] | Unset):
        content_digest (str | Unset):
    """

    revision: str | Unset = UNSET
    default_engine: str | Unset = UNSET
    enabled_engines: list[str] | Unset = UNSET
    content_digest: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        revision = self.revision

        default_engine = self.default_engine

        enabled_engines: list[str] | Unset = UNSET
        if not isinstance(self.enabled_engines, Unset):
            enabled_engines = self.enabled_engines

        content_digest = self.content_digest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if revision is not UNSET:
            field_dict["revision"] = revision
        if default_engine is not UNSET:
            field_dict["default_engine"] = default_engine
        if enabled_engines is not UNSET:
            field_dict["enabled_engines"] = enabled_engines
        if content_digest is not UNSET:
            field_dict["content_digest"] = content_digest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        revision = d.pop("revision", UNSET)

        default_engine = d.pop("default_engine", UNSET)

        enabled_engines = cast(list[str], d.pop("enabled_engines", UNSET))

        content_digest = d.pop("content_digest", UNSET)

        execution_engine_policy = cls(
            revision=revision,
            default_engine=default_engine,
            enabled_engines=enabled_engines,
            content_digest=content_digest,
        )

        execution_engine_policy.additional_properties = d
        return execution_engine_policy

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
