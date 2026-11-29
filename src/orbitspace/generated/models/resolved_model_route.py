from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_profile import ModelProfile
    from ..models.model_provider_health import ModelProviderHealth
    from ..models.resolved_model_route_budget import ResolvedModelRouteBudget
    from ..models.resolved_model_route_fallback import ResolvedModelRouteFallback
    from ..models.resolved_model_route_health_check import ResolvedModelRouteHealthCheck
    from ..models.resolved_model_route_pricing import ResolvedModelRoutePricing
    from ..models.resolved_model_route_rate_limits import ResolvedModelRouteRateLimits
    from ..models.resolved_registry_reference import ResolvedRegistryReference


T = TypeVar("T", bound="ResolvedModelRoute")


@_attrs_define
class ResolvedModelRoute:
    """
    Attributes:
        policy (ResolvedRegistryReference | Unset):
        provider (ResolvedRegistryReference | Unset):
        model_profile (ModelProfile | Unset): ModelProfile is immutable execution routing metadata plus the effective
            model
             invocation configuration. It never contains a credential value; every
             secret_ref is resolved by the Agent Runtime immediately before the AgentEngine
             invocation starts.
        health (ModelProviderHealth | Unset):
        route_index (int | Unset):
        priority (str | Unset):
        rate_limits (ResolvedModelRouteRateLimits | Unset):
        pricing (ResolvedModelRoutePricing | Unset):
        fallback (ResolvedModelRouteFallback | Unset):
        budget (ResolvedModelRouteBudget | Unset):
        health_check (ResolvedModelRouteHealthCheck | Unset):
    """

    policy: ResolvedRegistryReference | Unset = UNSET
    provider: ResolvedRegistryReference | Unset = UNSET
    model_profile: ModelProfile | Unset = UNSET
    health: ModelProviderHealth | Unset = UNSET
    route_index: int | Unset = UNSET
    priority: str | Unset = UNSET
    rate_limits: ResolvedModelRouteRateLimits | Unset = UNSET
    pricing: ResolvedModelRoutePricing | Unset = UNSET
    fallback: ResolvedModelRouteFallback | Unset = UNSET
    budget: ResolvedModelRouteBudget | Unset = UNSET
    health_check: ResolvedModelRouteHealthCheck | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = self.policy.to_dict()

        provider: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider.to_dict()

        model_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_profile, Unset):
            model_profile = self.model_profile.to_dict()

        health: dict[str, Any] | Unset = UNSET
        if not isinstance(self.health, Unset):
            health = self.health.to_dict()

        route_index = self.route_index

        priority = self.priority

        rate_limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate_limits, Unset):
            rate_limits = self.rate_limits.to_dict()

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

        fallback: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fallback, Unset):
            fallback = self.fallback.to_dict()

        budget: dict[str, Any] | Unset = UNSET
        if not isinstance(self.budget, Unset):
            budget = self.budget.to_dict()

        health_check: dict[str, Any] | Unset = UNSET
        if not isinstance(self.health_check, Unset):
            health_check = self.health_check.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy is not UNSET:
            field_dict["policy"] = policy
        if provider is not UNSET:
            field_dict["provider"] = provider
        if model_profile is not UNSET:
            field_dict["model_profile"] = model_profile
        if health is not UNSET:
            field_dict["health"] = health
        if route_index is not UNSET:
            field_dict["route_index"] = route_index
        if priority is not UNSET:
            field_dict["priority"] = priority
        if rate_limits is not UNSET:
            field_dict["rate_limits"] = rate_limits
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if fallback is not UNSET:
            field_dict["fallback"] = fallback
        if budget is not UNSET:
            field_dict["budget"] = budget
        if health_check is not UNSET:
            field_dict["health_check"] = health_check

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_profile import ModelProfile
        from ..models.model_provider_health import ModelProviderHealth
        from ..models.resolved_model_route_budget import ResolvedModelRouteBudget
        from ..models.resolved_model_route_fallback import ResolvedModelRouteFallback
        from ..models.resolved_model_route_health_check import (
            ResolvedModelRouteHealthCheck,
        )
        from ..models.resolved_model_route_pricing import ResolvedModelRoutePricing
        from ..models.resolved_model_route_rate_limits import (
            ResolvedModelRouteRateLimits,
        )
        from ..models.resolved_registry_reference import ResolvedRegistryReference

        d = dict(src_dict)
        _policy = d.pop("policy", UNSET)
        policy: ResolvedRegistryReference | Unset
        if isinstance(_policy, Unset):
            policy = UNSET
        else:
            policy = ResolvedRegistryReference.from_dict(_policy)

        _provider = d.pop("provider", UNSET)
        provider: ResolvedRegistryReference | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = ResolvedRegistryReference.from_dict(_provider)

        _model_profile = d.pop("model_profile", UNSET)
        model_profile: ModelProfile | Unset
        if isinstance(_model_profile, Unset):
            model_profile = UNSET
        else:
            model_profile = ModelProfile.from_dict(_model_profile)

        _health = d.pop("health", UNSET)
        health: ModelProviderHealth | Unset
        if isinstance(_health, Unset):
            health = UNSET
        else:
            health = ModelProviderHealth.from_dict(_health)

        route_index = d.pop("route_index", UNSET)

        priority = d.pop("priority", UNSET)

        _rate_limits = d.pop("rate_limits", UNSET)
        rate_limits: ResolvedModelRouteRateLimits | Unset
        if isinstance(_rate_limits, Unset):
            rate_limits = UNSET
        else:
            rate_limits = ResolvedModelRouteRateLimits.from_dict(_rate_limits)

        _pricing = d.pop("pricing", UNSET)
        pricing: ResolvedModelRoutePricing | Unset
        if isinstance(_pricing, Unset):
            pricing = UNSET
        else:
            pricing = ResolvedModelRoutePricing.from_dict(_pricing)

        _fallback = d.pop("fallback", UNSET)
        fallback: ResolvedModelRouteFallback | Unset
        if isinstance(_fallback, Unset):
            fallback = UNSET
        else:
            fallback = ResolvedModelRouteFallback.from_dict(_fallback)

        _budget = d.pop("budget", UNSET)
        budget: ResolvedModelRouteBudget | Unset
        if isinstance(_budget, Unset):
            budget = UNSET
        else:
            budget = ResolvedModelRouteBudget.from_dict(_budget)

        _health_check = d.pop("health_check", UNSET)
        health_check: ResolvedModelRouteHealthCheck | Unset
        if isinstance(_health_check, Unset):
            health_check = UNSET
        else:
            health_check = ResolvedModelRouteHealthCheck.from_dict(_health_check)

        resolved_model_route = cls(
            policy=policy,
            provider=provider,
            model_profile=model_profile,
            health=health,
            route_index=route_index,
            priority=priority,
            rate_limits=rate_limits,
            pricing=pricing,
            fallback=fallback,
            budget=budget,
            health_check=health_check,
        )

        resolved_model_route.additional_properties = d
        return resolved_model_route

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
