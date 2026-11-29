from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationEventReceipt")


@_attrs_define
class AutomationEventReceipt:
    """
    Attributes:
        id (str | Unset):
        source_id (str | Unset):
        source_event_id (str | Unset):
        event_type (str | Unset):
        subject (str | Unset):
        content_sha256 (str | Unset):
        status (str | Unset):
        match_count (int | Unset):
        received_by (str | Unset):
        created_at (datetime.datetime | Unset):
        payload_expires_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    source_id: str | Unset = UNSET
    source_event_id: str | Unset = UNSET
    event_type: str | Unset = UNSET
    subject: str | Unset = UNSET
    content_sha256: str | Unset = UNSET
    status: str | Unset = UNSET
    match_count: int | Unset = UNSET
    received_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    payload_expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source_id = self.source_id

        source_event_id = self.source_event_id

        event_type = self.event_type

        subject = self.subject

        content_sha256 = self.content_sha256

        status = self.status

        match_count = self.match_count

        received_by = self.received_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        payload_expires_at: str | Unset = UNSET
        if not isinstance(self.payload_expires_at, Unset):
            payload_expires_at = self.payload_expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if source_id is not UNSET:
            field_dict["source_id"] = source_id
        if source_event_id is not UNSET:
            field_dict["source_event_id"] = source_event_id
        if event_type is not UNSET:
            field_dict["event_type"] = event_type
        if subject is not UNSET:
            field_dict["subject"] = subject
        if content_sha256 is not UNSET:
            field_dict["content_sha256"] = content_sha256
        if status is not UNSET:
            field_dict["status"] = status
        if match_count is not UNSET:
            field_dict["match_count"] = match_count
        if received_by is not UNSET:
            field_dict["received_by"] = received_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if payload_expires_at is not UNSET:
            field_dict["payload_expires_at"] = payload_expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        source_id = d.pop("source_id", UNSET)

        source_event_id = d.pop("source_event_id", UNSET)

        event_type = d.pop("event_type", UNSET)

        subject = d.pop("subject", UNSET)

        content_sha256 = d.pop("content_sha256", UNSET)

        status = d.pop("status", UNSET)

        match_count = d.pop("match_count", UNSET)

        received_by = d.pop("received_by", UNSET)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _payload_expires_at = d.pop("payload_expires_at", UNSET)
        payload_expires_at: datetime.datetime | Unset
        if isinstance(_payload_expires_at, Unset):
            payload_expires_at = UNSET
        else:
            payload_expires_at = isoparse(_payload_expires_at)

        automation_event_receipt = cls(
            id=id,
            source_id=source_id,
            source_event_id=source_event_id,
            event_type=event_type,
            subject=subject,
            content_sha256=content_sha256,
            status=status,
            match_count=match_count,
            received_by=received_by,
            created_at=created_at,
            payload_expires_at=payload_expires_at,
        )

        automation_event_receipt.additional_properties = d
        return automation_event_receipt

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
