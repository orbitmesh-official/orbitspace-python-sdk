from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_artifact_delivery import ExternalArtifactDelivery


T = TypeVar("T", bound="ReportExternalArtifactDeliveriesRequest")


@_attrs_define
class ReportExternalArtifactDeliveriesRequest:
    """
    Attributes:
        deliveries (list[ExternalArtifactDelivery] | Unset):
    """

    deliveries: list[ExternalArtifactDelivery] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deliveries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deliveries, Unset):
            deliveries = []
            for deliveries_item_data in self.deliveries:
                deliveries_item = deliveries_item_data.to_dict()
                deliveries.append(deliveries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deliveries is not UNSET:
            field_dict["deliveries"] = deliveries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_artifact_delivery import ExternalArtifactDelivery

        d = dict(src_dict)
        _deliveries = d.pop("deliveries", UNSET)
        deliveries: list[ExternalArtifactDelivery] | Unset = UNSET
        if _deliveries is not UNSET:
            deliveries = []
            for deliveries_item_data in _deliveries:
                deliveries_item = ExternalArtifactDelivery.from_dict(
                    deliveries_item_data
                )

                deliveries.append(deliveries_item)

        report_external_artifact_deliveries_request = cls(
            deliveries=deliveries,
        )

        report_external_artifact_deliveries_request.additional_properties = d
        return report_external_artifact_deliveries_request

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
