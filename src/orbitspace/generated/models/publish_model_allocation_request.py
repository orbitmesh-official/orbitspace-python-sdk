from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_allocation_configuration import ModelAllocationConfiguration


T = TypeVar("T", bound="PublishModelAllocationRequest")


@_attrs_define
class PublishModelAllocationRequest:
    """
    Attributes:
        tenant_id (str | Unset):
        id (str | Unset): Omit for creation; publishing an existing allocation requires its version.
        name (str | Unset):
        credential_mode (str | Unset):
        is_default (bool | Unset):
        expected_state_version (str | Unset):
        configuration (ModelAllocationConfiguration | Unset):
        reason (str | Unset):
        idempotency_key (str | Unset):
    """

    tenant_id: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    credential_mode: str | Unset = UNSET
    is_default: bool | Unset = UNSET
    expected_state_version: str | Unset = UNSET
    configuration: ModelAllocationConfiguration | Unset = UNSET
    reason: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        id = self.id

        name = self.name

        credential_mode = self.credential_mode

        is_default = self.is_default

        expected_state_version = self.expected_state_version

        configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration, Unset):
            configuration = self.configuration.to_dict()

        reason = self.reason

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if credential_mode is not UNSET:
            field_dict["credential_mode"] = credential_mode
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if expected_state_version is not UNSET:
            field_dict["expected_state_version"] = expected_state_version
        if configuration is not UNSET:
            field_dict["configuration"] = configuration
        if reason is not UNSET:
            field_dict["reason"] = reason
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_allocation_configuration import ModelAllocationConfiguration

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        credential_mode = d.pop("credential_mode", UNSET)

        is_default = d.pop("is_default", UNSET)

        expected_state_version = d.pop("expected_state_version", UNSET)

        _configuration = d.pop("configuration", UNSET)
        configuration: ModelAllocationConfiguration | Unset
        if isinstance(_configuration, Unset):
            configuration = UNSET
        else:
            configuration = ModelAllocationConfiguration.from_dict(_configuration)

        reason = d.pop("reason", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        publish_model_allocation_request = cls(
            tenant_id=tenant_id,
            id=id,
            name=name,
            credential_mode=credential_mode,
            is_default=is_default,
            expected_state_version=expected_state_version,
            configuration=configuration,
            reason=reason,
            idempotency_key=idempotency_key,
        )

        publish_model_allocation_request.additional_properties = d
        return publish_model_allocation_request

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
