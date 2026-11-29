from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_deployment_revision import AgentDeploymentRevision


T = TypeVar("T", bound="ListAgentDeploymentRevisionsResponse")


@_attrs_define
class ListAgentDeploymentRevisionsResponse:
    """
    Attributes:
        revisions (list[AgentDeploymentRevision] | Unset):
        next_page_token (str | Unset):
    """

    revisions: list[AgentDeploymentRevision] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        revisions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.revisions, Unset):
            revisions = []
            for revisions_item_data in self.revisions:
                revisions_item = revisions_item_data.to_dict()
                revisions.append(revisions_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if revisions is not UNSET:
            field_dict["revisions"] = revisions
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_deployment_revision import AgentDeploymentRevision

        d = dict(src_dict)
        _revisions = d.pop("revisions", UNSET)
        revisions: list[AgentDeploymentRevision] | Unset = UNSET
        if _revisions is not UNSET:
            revisions = []
            for revisions_item_data in _revisions:
                revisions_item = AgentDeploymentRevision.from_dict(revisions_item_data)

                revisions.append(revisions_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_agent_deployment_revisions_response = cls(
            revisions=revisions,
            next_page_token=next_page_token,
        )

        list_agent_deployment_revisions_response.additional_properties = d
        return list_agent_deployment_revisions_response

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
