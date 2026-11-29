from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_client import IntegrationClient
    from ..models.integration_client_credential import IntegrationClientCredential


T = TypeVar("T", bound="CreateIntegrationClientResponse")


@_attrs_define
class CreateIntegrationClientResponse:
    """
    Attributes:
        client (IntegrationClient | Unset):
        credential (IntegrationClientCredential | Unset):
        client_secret (str | Unset):
    """

    client: IntegrationClient | Unset = UNSET
    credential: IntegrationClientCredential | Unset = UNSET
    client_secret: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client: dict[str, Any] | Unset = UNSET
        if not isinstance(self.client, Unset):
            client = self.client.to_dict()

        credential: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credential, Unset):
            credential = self.credential.to_dict()

        client_secret = self.client_secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if client is not UNSET:
            field_dict["client"] = client
        if credential is not UNSET:
            field_dict["credential"] = credential
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_client import IntegrationClient
        from ..models.integration_client_credential import IntegrationClientCredential

        d = dict(src_dict)
        _client = d.pop("client", UNSET)
        client: IntegrationClient | Unset
        if isinstance(_client, Unset):
            client = UNSET
        else:
            client = IntegrationClient.from_dict(_client)

        _credential = d.pop("credential", UNSET)
        credential: IntegrationClientCredential | Unset
        if isinstance(_credential, Unset):
            credential = UNSET
        else:
            credential = IntegrationClientCredential.from_dict(_credential)

        client_secret = d.pop("client_secret", UNSET)

        create_integration_client_response = cls(
            client=client,
            credential=credential,
            client_secret=client_secret,
        )

        create_integration_client_response.additional_properties = d
        return create_integration_client_response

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
