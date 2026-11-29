from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_runtime_spec_constraints import (
        EnvironmentRuntimeSpecConstraints,
    )


T = TypeVar("T", bound="EnvironmentRuntimeSpec")


@_attrs_define
class EnvironmentRuntimeSpec:
    """
    Attributes:
        profile_id (str | Unset):
        image (str | Unset):
        packages (list[str] | Unset):
        constraints (EnvironmentRuntimeSpecConstraints | Unset):
    """

    profile_id: str | Unset = UNSET
    image: str | Unset = UNSET
    packages: list[str] | Unset = UNSET
    constraints: EnvironmentRuntimeSpecConstraints | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profile_id = self.profile_id

        image = self.image

        packages: list[str] | Unset = UNSET
        if not isinstance(self.packages, Unset):
            packages = self.packages

        constraints: dict[str, Any] | Unset = UNSET
        if not isinstance(self.constraints, Unset):
            constraints = self.constraints.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if profile_id is not UNSET:
            field_dict["profile_id"] = profile_id
        if image is not UNSET:
            field_dict["image"] = image
        if packages is not UNSET:
            field_dict["packages"] = packages
        if constraints is not UNSET:
            field_dict["constraints"] = constraints

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_runtime_spec_constraints import (
            EnvironmentRuntimeSpecConstraints,
        )

        d = dict(src_dict)
        profile_id = d.pop("profile_id", UNSET)

        image = d.pop("image", UNSET)

        packages = cast(list[str], d.pop("packages", UNSET))

        _constraints = d.pop("constraints", UNSET)
        constraints: EnvironmentRuntimeSpecConstraints | Unset
        if isinstance(_constraints, Unset):
            constraints = UNSET
        else:
            constraints = EnvironmentRuntimeSpecConstraints.from_dict(_constraints)

        environment_runtime_spec = cls(
            profile_id=profile_id,
            image=image,
            packages=packages,
            constraints=constraints,
        )

        environment_runtime_spec.additional_properties = d
        return environment_runtime_spec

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
