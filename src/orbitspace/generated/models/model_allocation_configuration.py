from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_allocation_budget import ModelAllocationBudget
    from ..models.model_allocation_rate_limits import ModelAllocationRateLimits


T = TypeVar("T", bound="ModelAllocationConfiguration")


@_attrs_define
class ModelAllocationConfiguration:
    """
    Attributes:
        provider_version_id (str | Unset):
        managed_secret_id (str | Unset):
        enabled_models (list[str] | Unset):
        default_model (str | Unset):
        rate_limits (ModelAllocationRateLimits | Unset):
        budget (ModelAllocationBudget | Unset):
        supplier_price_book_id (str | Unset): Price assignments are platform-managed, including on BYOK allocations.
             Supplier price-book references are omitted from tenant responses.
        tenant_price_book_id (str | Unset):
        monthly_tenant_charge_limit_microunits (str | Unset): Platform-managed. Absence is unlimited; zero is an
            explicit zero ceiling.
             Currency is that of the assigned tenant price book, never supplier cost.
    """

    provider_version_id: str | Unset = UNSET
    managed_secret_id: str | Unset = UNSET
    enabled_models: list[str] | Unset = UNSET
    default_model: str | Unset = UNSET
    rate_limits: ModelAllocationRateLimits | Unset = UNSET
    budget: ModelAllocationBudget | Unset = UNSET
    supplier_price_book_id: str | Unset = UNSET
    tenant_price_book_id: str | Unset = UNSET
    monthly_tenant_charge_limit_microunits: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_version_id = self.provider_version_id

        managed_secret_id = self.managed_secret_id

        enabled_models: list[str] | Unset = UNSET
        if not isinstance(self.enabled_models, Unset):
            enabled_models = self.enabled_models

        default_model = self.default_model

        rate_limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate_limits, Unset):
            rate_limits = self.rate_limits.to_dict()

        budget: dict[str, Any] | Unset = UNSET
        if not isinstance(self.budget, Unset):
            budget = self.budget.to_dict()

        supplier_price_book_id = self.supplier_price_book_id

        tenant_price_book_id = self.tenant_price_book_id

        monthly_tenant_charge_limit_microunits = (
            self.monthly_tenant_charge_limit_microunits
        )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if provider_version_id is not UNSET:
            field_dict["provider_version_id"] = provider_version_id
        if managed_secret_id is not UNSET:
            field_dict["managed_secret_id"] = managed_secret_id
        if enabled_models is not UNSET:
            field_dict["enabled_models"] = enabled_models
        if default_model is not UNSET:
            field_dict["default_model"] = default_model
        if rate_limits is not UNSET:
            field_dict["rate_limits"] = rate_limits
        if budget is not UNSET:
            field_dict["budget"] = budget
        if supplier_price_book_id is not UNSET:
            field_dict["supplier_price_book_id"] = supplier_price_book_id
        if tenant_price_book_id is not UNSET:
            field_dict["tenant_price_book_id"] = tenant_price_book_id
        if monthly_tenant_charge_limit_microunits is not UNSET:
            field_dict["monthly_tenant_charge_limit_microunits"] = (
                monthly_tenant_charge_limit_microunits
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_allocation_budget import ModelAllocationBudget
        from ..models.model_allocation_rate_limits import ModelAllocationRateLimits

        d = dict(src_dict)
        provider_version_id = d.pop("provider_version_id", UNSET)

        managed_secret_id = d.pop("managed_secret_id", UNSET)

        enabled_models = cast(list[str], d.pop("enabled_models", UNSET))

        default_model = d.pop("default_model", UNSET)

        _rate_limits = d.pop("rate_limits", UNSET)
        rate_limits: ModelAllocationRateLimits | Unset
        if isinstance(_rate_limits, Unset):
            rate_limits = UNSET
        else:
            rate_limits = ModelAllocationRateLimits.from_dict(_rate_limits)

        _budget = d.pop("budget", UNSET)
        budget: ModelAllocationBudget | Unset
        if isinstance(_budget, Unset):
            budget = UNSET
        else:
            budget = ModelAllocationBudget.from_dict(_budget)

        supplier_price_book_id = d.pop("supplier_price_book_id", UNSET)

        tenant_price_book_id = d.pop("tenant_price_book_id", UNSET)

        monthly_tenant_charge_limit_microunits = d.pop(
            "monthly_tenant_charge_limit_microunits", UNSET
        )

        model_allocation_configuration = cls(
            provider_version_id=provider_version_id,
            managed_secret_id=managed_secret_id,
            enabled_models=enabled_models,
            default_model=default_model,
            rate_limits=rate_limits,
            budget=budget,
            supplier_price_book_id=supplier_price_book_id,
            tenant_price_book_id=tenant_price_book_id,
            monthly_tenant_charge_limit_microunits=monthly_tenant_charge_limit_microunits,
        )

        model_allocation_configuration.additional_properties = d
        return model_allocation_configuration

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
