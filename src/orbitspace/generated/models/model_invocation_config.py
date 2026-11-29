from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelInvocationConfig")


@_attrs_define
class ModelInvocationConfig:
    """ModelInvocationConfig is shared by Agent defaults, Task overrides and the
    effective Run snapshot. reasoning_effort is a provider-advertised identifier
    such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
    provider's evolving vocabulary into a protobuf enum. Empty Task fields
    inherit the Agent/provider default.

       Attributes:
           model (str | Unset):
           reasoning_effort (str | Unset):
    """

    model: str | Unset = UNSET
    reasoning_effort: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        reasoning_effort = self.reasoning_effort

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model is not UNSET:
            field_dict["model"] = model
        if reasoning_effort is not UNSET:
            field_dict["reasoning_effort"] = reasoning_effort

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model = d.pop("model", UNSET)

        reasoning_effort = d.pop("reasoning_effort", UNSET)

        model_invocation_config = cls(
            model=model,
            reasoning_effort=reasoning_effort,
        )

        model_invocation_config.additional_properties = d
        return model_invocation_config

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
