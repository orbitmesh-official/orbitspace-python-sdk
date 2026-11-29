from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_catalog_entry import ModelCatalogEntry


T = TypeVar("T", bound="ModelCatalog")


@_attrs_define
class ModelCatalog:
    """
    Attributes:
        provider (str | Unset):
        provider_name (str | Unset):
        source (str | Unset):
        models (list[ModelCatalogEntry] | Unset):
        fetched_at (datetime.datetime | Unset):
        cache_ttl_seconds (int | Unset):
    """

    provider: str | Unset = UNSET
    provider_name: str | Unset = UNSET
    source: str | Unset = UNSET
    models: list[ModelCatalogEntry] | Unset = UNSET
    fetched_at: datetime.datetime | Unset = UNSET
    cache_ttl_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        provider_name = self.provider_name

        source = self.source

        models: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.models, Unset):
            models = []
            for models_item_data in self.models:
                models_item = models_item_data.to_dict()
                models.append(models_item)

        fetched_at: str | Unset = UNSET
        if not isinstance(self.fetched_at, Unset):
            fetched_at = self.fetched_at.isoformat()

        cache_ttl_seconds = self.cache_ttl_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_name is not UNSET:
            field_dict["provider_name"] = provider_name
        if source is not UNSET:
            field_dict["source"] = source
        if models is not UNSET:
            field_dict["models"] = models
        if fetched_at is not UNSET:
            field_dict["fetched_at"] = fetched_at
        if cache_ttl_seconds is not UNSET:
            field_dict["cache_ttl_seconds"] = cache_ttl_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_catalog_entry import ModelCatalogEntry

        d = dict(src_dict)
        provider = d.pop("provider", UNSET)

        provider_name = d.pop("provider_name", UNSET)

        source = d.pop("source", UNSET)

        _models = d.pop("models", UNSET)
        models: list[ModelCatalogEntry] | Unset = UNSET
        if _models is not UNSET:
            models = []
            for models_item_data in _models:
                models_item = ModelCatalogEntry.from_dict(models_item_data)

                models.append(models_item)

        _fetched_at = d.pop("fetched_at", UNSET)
        fetched_at: datetime.datetime | Unset
        if isinstance(_fetched_at, Unset):
            fetched_at = UNSET
        else:
            fetched_at = isoparse(_fetched_at)

        cache_ttl_seconds = d.pop("cache_ttl_seconds", UNSET)

        model_catalog = cls(
            provider=provider,
            provider_name=provider_name,
            source=source,
            models=models,
            fetched_at=fetched_at,
            cache_ttl_seconds=cache_ttl_seconds,
        )

        model_catalog.additional_properties = d
        return model_catalog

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
