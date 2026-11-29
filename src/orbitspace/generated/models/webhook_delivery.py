from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_delivery_attempt import WebhookDeliveryAttempt


T = TypeVar("T", bound="WebhookDelivery")


@_attrs_define
class WebhookDelivery:
    """
    Attributes:
        id (str | Unset):
        subscription_id (str | Unset):
        event_id (str | Unset):
        event_type (str | Unset):
        subject (str | Unset):
        status (str | Unset):
        attempts (int | Unset):
        response_status (int | Unset):
        last_error (str | Unset):
        available_at (datetime.datetime | Unset):
        delivered_at (datetime.datetime | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        is_test (bool | Unset):
        event_json (str | Unset): Only populated by GetWebhookDelivery, not the summary list.
        attempt_history (list[WebhookDeliveryAttempt] | Unset):
        delivery_state (str | Unset): Extensible durable state, including outcome_unknown; legacy status stays
            compatible.
    """

    id: str | Unset = UNSET
    subscription_id: str | Unset = UNSET
    event_id: str | Unset = UNSET
    event_type: str | Unset = UNSET
    subject: str | Unset = UNSET
    status: str | Unset = UNSET
    attempts: int | Unset = UNSET
    response_status: int | Unset = UNSET
    last_error: str | Unset = UNSET
    available_at: datetime.datetime | Unset = UNSET
    delivered_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    is_test: bool | Unset = UNSET
    event_json: str | Unset = UNSET
    attempt_history: list[WebhookDeliveryAttempt] | Unset = UNSET
    delivery_state: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        subscription_id = self.subscription_id

        event_id = self.event_id

        event_type = self.event_type

        subject = self.subject

        status = self.status

        attempts = self.attempts

        response_status = self.response_status

        last_error = self.last_error

        available_at: str | Unset = UNSET
        if not isinstance(self.available_at, Unset):
            available_at = self.available_at.isoformat()

        delivered_at: str | Unset = UNSET
        if not isinstance(self.delivered_at, Unset):
            delivered_at = self.delivered_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        is_test = self.is_test

        event_json = self.event_json

        attempt_history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempt_history, Unset):
            attempt_history = []
            for attempt_history_item_data in self.attempt_history:
                attempt_history_item = attempt_history_item_data.to_dict()
                attempt_history.append(attempt_history_item)

        delivery_state = self.delivery_state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if subscription_id is not UNSET:
            field_dict["subscription_id"] = subscription_id
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if event_type is not UNSET:
            field_dict["event_type"] = event_type
        if subject is not UNSET:
            field_dict["subject"] = subject
        if status is not UNSET:
            field_dict["status"] = status
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if response_status is not UNSET:
            field_dict["response_status"] = response_status
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if available_at is not UNSET:
            field_dict["available_at"] = available_at
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if is_test is not UNSET:
            field_dict["is_test"] = is_test
        if event_json is not UNSET:
            field_dict["event_json"] = event_json
        if attempt_history is not UNSET:
            field_dict["attempt_history"] = attempt_history
        if delivery_state is not UNSET:
            field_dict["delivery_state"] = delivery_state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_delivery_attempt import WebhookDeliveryAttempt

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        subscription_id = d.pop("subscription_id", UNSET)

        event_id = d.pop("event_id", UNSET)

        event_type = d.pop("event_type", UNSET)

        subject = d.pop("subject", UNSET)

        status = d.pop("status", UNSET)

        attempts = d.pop("attempts", UNSET)

        response_status = d.pop("response_status", UNSET)

        last_error = d.pop("last_error", UNSET)

        _available_at = d.pop("available_at", UNSET)
        available_at: datetime.datetime | Unset
        if isinstance(_available_at, Unset):
            available_at = UNSET
        else:
            available_at = isoparse(_available_at)

        _delivered_at = d.pop("delivered_at", UNSET)
        delivered_at: datetime.datetime | Unset
        if isinstance(_delivered_at, Unset):
            delivered_at = UNSET
        else:
            delivered_at = isoparse(_delivered_at)

        _created_at = d.pop("created_at", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        is_test = d.pop("is_test", UNSET)

        event_json = d.pop("event_json", UNSET)

        _attempt_history = d.pop("attempt_history", UNSET)
        attempt_history: list[WebhookDeliveryAttempt] | Unset = UNSET
        if _attempt_history is not UNSET:
            attempt_history = []
            for attempt_history_item_data in _attempt_history:
                attempt_history_item = WebhookDeliveryAttempt.from_dict(
                    attempt_history_item_data
                )

                attempt_history.append(attempt_history_item)

        delivery_state = d.pop("delivery_state", UNSET)

        webhook_delivery = cls(
            id=id,
            subscription_id=subscription_id,
            event_id=event_id,
            event_type=event_type,
            subject=subject,
            status=status,
            attempts=attempts,
            response_status=response_status,
            last_error=last_error,
            available_at=available_at,
            delivered_at=delivered_at,
            created_at=created_at,
            updated_at=updated_at,
            is_test=is_test,
            event_json=event_json,
            attempt_history=attempt_history,
            delivery_state=delivery_state,
        )

        webhook_delivery.additional_properties = d
        return webhook_delivery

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
