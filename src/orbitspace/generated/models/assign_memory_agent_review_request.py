from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.memory_agent_review_policy import MemoryAgentReviewPolicy


T = TypeVar("T", bound="AssignMemoryAgentReviewRequest")


@_attrs_define
class AssignMemoryAgentReviewRequest:
    """
    Attributes:
        id (str | Unset):
        expected_state_version (str | Unset):
        workspace_id (str | Unset):
        policy (MemoryAgentReviewPolicy | Unset):
        allow_publication (bool | Unset): Explicit durable consent to publish if this independent review approves.
        idempotency_key (str | Unset):
    """

    id: str | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    workspace_id: str | Unset = UNSET
    policy: MemoryAgentReviewPolicy | Unset = UNSET
    allow_publication: bool | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        expected_state_version = self.expected_state_version

        workspace_id = self.workspace_id

        policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = self.policy.to_dict()

        allow_publication = self.allow_publication

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if workspace_id is not UNSET:
            field_dict["workspace_id"] = workspace_id
        if policy is not UNSET:
            field_dict["policy"] = policy
        if allow_publication is not UNSET:
            field_dict["allow_publication"] = allow_publication
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.memory_agent_review_policy import MemoryAgentReviewPolicy

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        workspace_id = d.pop("workspace_id", UNSET)

        _policy = d.pop("policy", UNSET)
        policy: MemoryAgentReviewPolicy | Unset
        if isinstance(_policy, Unset):
            policy = UNSET
        else:
            policy = MemoryAgentReviewPolicy.from_dict(_policy)

        allow_publication = d.pop("allow_publication", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        assign_memory_agent_review_request = cls(
            id=id,
            expected_state_version=expected_state_version,
            workspace_id=workspace_id,
            policy=policy,
            allow_publication=allow_publication,
            idempotency_key=idempotency_key,
        )

        assign_memory_agent_review_request.additional_properties = d
        return assign_memory_agent_review_request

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
