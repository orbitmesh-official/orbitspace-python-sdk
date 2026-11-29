from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_invocation_request_input import CreateInvocationRequestInput


T = TypeVar("T", bound="CreateInvocationRequest")


@_attrs_define
class CreateInvocationRequest:
    """
    Attributes:
        deployment_id (str | Unset):
        idempotency_key (str | Unset):
        external_subject_hash (str | Unset):
        input_ (CreateInvocationRequestInput | Unset):
        input_artifact_ids (list[str] | Unset):
        edge_resource_handle_ids (list[str] | Unset):
    """

    deployment_id: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    external_subject_hash: str | Unset = UNSET
    input_: CreateInvocationRequestInput | Unset = UNSET
    input_artifact_ids: list[str] | Unset = UNSET
    edge_resource_handle_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployment_id = self.deployment_id

        idempotency_key = self.idempotency_key

        external_subject_hash = self.external_subject_hash

        input_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = self.input_.to_dict()

        input_artifact_ids: list[str] | Unset = UNSET
        if not isinstance(self.input_artifact_ids, Unset):
            input_artifact_ids = self.input_artifact_ids

        edge_resource_handle_ids: list[str] | Unset = UNSET
        if not isinstance(self.edge_resource_handle_ids, Unset):
            edge_resource_handle_ids = self.edge_resource_handle_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deployment_id is not UNSET:
            field_dict["deployment_id"] = deployment_id
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if external_subject_hash is not UNSET:
            field_dict["external_subject_hash"] = external_subject_hash
        if input_ is not UNSET:
            field_dict["input"] = input_
        if input_artifact_ids is not UNSET:
            field_dict["input_artifact_ids"] = input_artifact_ids
        if edge_resource_handle_ids is not UNSET:
            field_dict["edge_resource_handle_ids"] = edge_resource_handle_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_invocation_request_input import (
            CreateInvocationRequestInput,
        )

        d = dict(src_dict)
        deployment_id = d.pop("deployment_id", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        external_subject_hash = d.pop("external_subject_hash", UNSET)

        _input_ = d.pop("input", UNSET)
        input_: CreateInvocationRequestInput | Unset
        if isinstance(_input_, Unset):
            input_ = UNSET
        else:
            input_ = CreateInvocationRequestInput.from_dict(_input_)

        input_artifact_ids = cast(list[str], d.pop("input_artifact_ids", UNSET))

        edge_resource_handle_ids = cast(
            list[str], d.pop("edge_resource_handle_ids", UNSET)
        )

        create_invocation_request = cls(
            deployment_id=deployment_id,
            idempotency_key=idempotency_key,
            external_subject_hash=external_subject_hash,
            input_=input_,
            input_artifact_ids=input_artifact_ids,
            edge_resource_handle_ids=edge_resource_handle_ids,
        )

        create_invocation_request.additional_properties = d
        return create_invocation_request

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
