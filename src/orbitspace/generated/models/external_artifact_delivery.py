from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_artifact_delivery_attributes import (
        ExternalArtifactDeliveryAttributes,
    )


T = TypeVar("T", bound="ExternalArtifactDelivery")


@_attrs_define
class ExternalArtifactDelivery:
    """ExternalArtifactDelivery records bytes already delivered by an
    operator-owned CDN, object proxy or download gateway. delivery_path is a
    stable non-secret identifier, not a URL.

       Attributes:
           source_event_id (str | Unset):
           artifact_id (str | Unset):
           delivery_path (str | Unset):
           request_id (str | Unset):
           delivered_bytes (str | Unset):
           started_at (datetime.datetime | Unset):
           ended_at (datetime.datetime | Unset):
           observed_at (datetime.datetime | Unset):
           attributes (ExternalArtifactDeliveryAttributes | Unset):
    """

    source_event_id: str | Unset = UNSET
    artifact_id: str | Unset = UNSET
    delivery_path: str | Unset = UNSET
    request_id: str | Unset = UNSET
    delivered_bytes: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    ended_at: datetime.datetime | Unset = UNSET
    observed_at: datetime.datetime | Unset = UNSET
    attributes: ExternalArtifactDeliveryAttributes | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_event_id = self.source_event_id

        artifact_id = self.artifact_id

        delivery_path = self.delivery_path

        request_id = self.request_id

        delivered_bytes = self.delivered_bytes

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        ended_at: str | Unset = UNSET
        if not isinstance(self.ended_at, Unset):
            ended_at = self.ended_at.isoformat()

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_event_id is not UNSET:
            field_dict["source_event_id"] = source_event_id
        if artifact_id is not UNSET:
            field_dict["artifact_id"] = artifact_id
        if delivery_path is not UNSET:
            field_dict["delivery_path"] = delivery_path
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if delivered_bytes is not UNSET:
            field_dict["delivered_bytes"] = delivered_bytes
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if attributes is not UNSET:
            field_dict["attributes"] = attributes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_artifact_delivery_attributes import (
            ExternalArtifactDeliveryAttributes,
        )

        d = dict(src_dict)
        source_event_id = d.pop("source_event_id", UNSET)

        artifact_id = d.pop("artifact_id", UNSET)

        delivery_path = d.pop("delivery_path", UNSET)

        request_id = d.pop("request_id", UNSET)

        delivered_bytes = d.pop("delivered_bytes", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)

        _ended_at = d.pop("ended_at", UNSET)
        ended_at: datetime.datetime | Unset
        if isinstance(_ended_at, Unset):
            ended_at = UNSET
        else:
            ended_at = isoparse(_ended_at)

        _observed_at = d.pop("observed_at", UNSET)
        observed_at: datetime.datetime | Unset
        if isinstance(_observed_at, Unset):
            observed_at = UNSET
        else:
            observed_at = isoparse(_observed_at)

        _attributes = d.pop("attributes", UNSET)
        attributes: ExternalArtifactDeliveryAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = ExternalArtifactDeliveryAttributes.from_dict(_attributes)

        external_artifact_delivery = cls(
            source_event_id=source_event_id,
            artifact_id=artifact_id,
            delivery_path=delivery_path,
            request_id=request_id,
            delivered_bytes=delivered_bytes,
            started_at=started_at,
            ended_at=ended_at,
            observed_at=observed_at,
            attributes=attributes,
        )

        external_artifact_delivery.additional_properties = d
        return external_artifact_delivery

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
