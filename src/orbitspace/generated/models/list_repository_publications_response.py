from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_publication import RepositoryPublication


T = TypeVar("T", bound="ListRepositoryPublicationsResponse")


@_attrs_define
class ListRepositoryPublicationsResponse:
    """
    Attributes:
        publications (list[RepositoryPublication] | Unset):
        next_page_token (str | Unset):
    """

    publications: list[RepositoryPublication] | Unset = UNSET
    next_page_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        publications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.publications, Unset):
            publications = []
            for publications_item_data in self.publications:
                publications_item = publications_item_data.to_dict()
                publications.append(publications_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if publications is not UNSET:
            field_dict["publications"] = publications
        if next_page_token is not UNSET:
            field_dict["next_page_token"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_publication import RepositoryPublication

        d = dict(src_dict)
        _publications = d.pop("publications", UNSET)
        publications: list[RepositoryPublication] | Unset = UNSET
        if _publications is not UNSET:
            publications = []
            for publications_item_data in _publications:
                publications_item = RepositoryPublication.from_dict(
                    publications_item_data
                )

                publications.append(publications_item)

        next_page_token = d.pop("next_page_token", UNSET)

        list_repository_publications_response = cls(
            publications=publications,
            next_page_token=next_page_token,
        )

        list_repository_publications_response.additional_properties = d
        return list_repository_publications_response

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
