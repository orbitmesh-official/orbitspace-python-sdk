from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.automation_channel_candidate import AutomationChannelCandidate
    from ..models.automation_channel_verification_challenge import (
        AutomationChannelVerificationChallenge,
    )


T = TypeVar("T", bound="InspectAutomationChannelResponse")


@_attrs_define
class InspectAutomationChannelResponse:
    """
    Attributes:
        account_id (str | Unset):
        username (str | Unset):
        display_name (str | Unset):
        webhook_present (bool | Unset):
        callback_matches (bool | Unset):
        candidates (list[AutomationChannelCandidate] | Unset):
        verification_challenge (AutomationChannelVerificationChallenge | Unset):
    """

    account_id: str | Unset = UNSET
    username: str | Unset = UNSET
    display_name: str | Unset = UNSET
    webhook_present: bool | Unset = UNSET
    callback_matches: bool | Unset = UNSET
    candidates: list[AutomationChannelCandidate] | Unset = UNSET
    verification_challenge: AutomationChannelVerificationChallenge | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        username = self.username

        display_name = self.display_name

        webhook_present = self.webhook_present

        callback_matches = self.callback_matches

        candidates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.candidates, Unset):
            candidates = []
            for candidates_item_data in self.candidates:
                candidates_item = candidates_item_data.to_dict()
                candidates.append(candidates_item)

        verification_challenge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.verification_challenge, Unset):
            verification_challenge = self.verification_challenge.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if username is not UNSET:
            field_dict["username"] = username
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if webhook_present is not UNSET:
            field_dict["webhook_present"] = webhook_present
        if callback_matches is not UNSET:
            field_dict["callback_matches"] = callback_matches
        if candidates is not UNSET:
            field_dict["candidates"] = candidates
        if verification_challenge is not UNSET:
            field_dict["verification_challenge"] = verification_challenge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automation_channel_candidate import AutomationChannelCandidate
        from ..models.automation_channel_verification_challenge import (
            AutomationChannelVerificationChallenge,
        )

        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        username = d.pop("username", UNSET)

        display_name = d.pop("display_name", UNSET)

        webhook_present = d.pop("webhook_present", UNSET)

        callback_matches = d.pop("callback_matches", UNSET)

        _candidates = d.pop("candidates", UNSET)
        candidates: list[AutomationChannelCandidate] | Unset = UNSET
        if _candidates is not UNSET:
            candidates = []
            for candidates_item_data in _candidates:
                candidates_item = AutomationChannelCandidate.from_dict(
                    candidates_item_data
                )

                candidates.append(candidates_item)

        _verification_challenge = d.pop("verification_challenge", UNSET)
        verification_challenge: AutomationChannelVerificationChallenge | Unset
        if isinstance(_verification_challenge, Unset):
            verification_challenge = UNSET
        else:
            verification_challenge = AutomationChannelVerificationChallenge.from_dict(
                _verification_challenge
            )

        inspect_automation_channel_response = cls(
            account_id=account_id,
            username=username,
            display_name=display_name,
            webhook_present=webhook_present,
            callback_matches=callback_matches,
            candidates=candidates,
            verification_challenge=verification_challenge,
        )

        inspect_automation_channel_response.additional_properties = d
        return inspect_automation_channel_response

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
