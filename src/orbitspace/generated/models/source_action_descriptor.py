from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_action_descriptor_input_schema import (
        SourceActionDescriptorInputSchema,
    )
    from ..models.source_action_descriptor_permissions import (
        SourceActionDescriptorPermissions,
    )


T = TypeVar("T", bound="SourceActionDescriptor")


@_attrs_define
class SourceActionDescriptor:
    """
    Attributes:
        id (str | Unset):
        binding (str | Unset):
        name (str | Unset):
        description (str | Unset):
        mutating (bool | Unset):
        resource (str | Unset):
        operation (str | Unset):
        input_schema (SourceActionDescriptorInputSchema | Unset):
        permissions (SourceActionDescriptorPermissions | Unset):
    """

    id: str | Unset = UNSET
    binding: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    mutating: bool | Unset = UNSET
    resource: str | Unset = UNSET
    operation: str | Unset = UNSET
    input_schema: SourceActionDescriptorInputSchema | Unset = UNSET
    permissions: SourceActionDescriptorPermissions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        binding = self.binding

        name = self.name

        description = self.description

        mutating = self.mutating

        resource = self.resource

        operation = self.operation

        input_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_schema, Unset):
            input_schema = self.input_schema.to_dict()

        permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if binding is not UNSET:
            field_dict["binding"] = binding
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if mutating is not UNSET:
            field_dict["mutating"] = mutating
        if resource is not UNSET:
            field_dict["resource"] = resource
        if operation is not UNSET:
            field_dict["operation"] = operation
        if input_schema is not UNSET:
            field_dict["input_schema"] = input_schema
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_action_descriptor_input_schema import (
            SourceActionDescriptorInputSchema,
        )
        from ..models.source_action_descriptor_permissions import (
            SourceActionDescriptorPermissions,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        binding = d.pop("binding", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        mutating = d.pop("mutating", UNSET)

        resource = d.pop("resource", UNSET)

        operation = d.pop("operation", UNSET)

        _input_schema = d.pop("input_schema", UNSET)
        input_schema: SourceActionDescriptorInputSchema | Unset
        if isinstance(_input_schema, Unset):
            input_schema = UNSET
        else:
            input_schema = SourceActionDescriptorInputSchema.from_dict(_input_schema)

        _permissions = d.pop("permissions", UNSET)
        permissions: SourceActionDescriptorPermissions | Unset
        if isinstance(_permissions, Unset):
            permissions = UNSET
        else:
            permissions = SourceActionDescriptorPermissions.from_dict(_permissions)

        source_action_descriptor = cls(
            id=id,
            binding=binding,
            name=name,
            description=description,
            mutating=mutating,
            resource=resource,
            operation=operation,
            input_schema=input_schema,
            permissions=permissions,
        )

        source_action_descriptor.additional_properties = d
        return source_action_descriptor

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
