from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_transport_capability import ModelTransportCapability


T = TypeVar("T", bound="ModelCompatibilityReport")


@_attrs_define
class ModelCompatibilityReport:
    """
    Attributes:
        provider (str | Unset):
        provider_name (str | Unset):
        model (str | Unset):
        transports (list[ModelTransportCapability] | Unset):
        recommended_response_delivery_mode (str | Unset):
        provider_stored_state_tested (bool | Unset):
        provider_stored_state_supported (bool | Unset):
        checked_at (datetime.datetime | Unset):
    """

    provider: str | Unset = UNSET
    provider_name: str | Unset = UNSET
    model: str | Unset = UNSET
    transports: list[ModelTransportCapability] | Unset = UNSET
    recommended_response_delivery_mode: str | Unset = UNSET
    provider_stored_state_tested: bool | Unset = UNSET
    provider_stored_state_supported: bool | Unset = UNSET
    checked_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        provider_name = self.provider_name

        model = self.model

        transports: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.transports, Unset):
            transports = []
            for transports_item_data in self.transports:
                transports_item = transports_item_data.to_dict()
                transports.append(transports_item)

        recommended_response_delivery_mode = self.recommended_response_delivery_mode

        provider_stored_state_tested = self.provider_stored_state_tested

        provider_stored_state_supported = self.provider_stored_state_supported

        checked_at: str | Unset = UNSET
        if not isinstance(self.checked_at, Unset):
            checked_at = self.checked_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_name is not UNSET:
            field_dict["provider_name"] = provider_name
        if model is not UNSET:
            field_dict["model"] = model
        if transports is not UNSET:
            field_dict["transports"] = transports
        if recommended_response_delivery_mode is not UNSET:
            field_dict["recommended_response_delivery_mode"] = (
                recommended_response_delivery_mode
            )
        if provider_stored_state_tested is not UNSET:
            field_dict["provider_stored_state_tested"] = provider_stored_state_tested
        if provider_stored_state_supported is not UNSET:
            field_dict["provider_stored_state_supported"] = (
                provider_stored_state_supported
            )
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_transport_capability import ModelTransportCapability

        d = dict(src_dict)
        provider = d.pop("provider", UNSET)

        provider_name = d.pop("provider_name", UNSET)

        model = d.pop("model", UNSET)

        _transports = d.pop("transports", UNSET)
        transports: list[ModelTransportCapability] | Unset = UNSET
        if _transports is not UNSET:
            transports = []
            for transports_item_data in _transports:
                transports_item = ModelTransportCapability.from_dict(
                    transports_item_data
                )

                transports.append(transports_item)

        recommended_response_delivery_mode = d.pop(
            "recommended_response_delivery_mode", UNSET
        )

        provider_stored_state_tested = d.pop("provider_stored_state_tested", UNSET)

        provider_stored_state_supported = d.pop(
            "provider_stored_state_supported", UNSET
        )

        _checked_at = d.pop("checked_at", UNSET)
        checked_at: datetime.datetime | Unset
        if isinstance(_checked_at, Unset):
            checked_at = UNSET
        else:
            checked_at = isoparse(_checked_at)

        model_compatibility_report = cls(
            provider=provider,
            provider_name=provider_name,
            model=model,
            transports=transports,
            recommended_response_delivery_mode=recommended_response_delivery_mode,
            provider_stored_state_tested=provider_stored_state_tested,
            provider_stored_state_supported=provider_stored_state_supported,
            checked_at=checked_at,
        )

        model_compatibility_report.additional_properties = d
        return model_compatibility_report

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
