from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commercial_status_current import CommercialStatusCurrent
    from ..models.commercial_status_dimensions import CommercialStatusDimensions
    from ..models.commercial_status_limits import CommercialStatusLimits
    from ..models.commercial_status_reserved import CommercialStatusReserved
    from ..models.commercial_status_sources import CommercialStatusSources


T = TypeVar("T", bound="CommercialStatus")


@_attrs_define
class CommercialStatus:
    """
    Attributes:
        tenant_id (str | Unset):
        enforced (bool | Unset):
        state (str | Unset):
        version (str | Unset):
        plan_id (str | Unset):
        plan_key (str | Unset):
        plan_name (str | Unset):
        expires_at (datetime.datetime | Unset):
        period_start (datetime.datetime | Unset):
        period_end (datetime.datetime | Unset):
        limits (CommercialStatusLimits | Unset):
        current (CommercialStatusCurrent | Unset):
        reserved (CommercialStatusReserved | Unset):
        sources (CommercialStatusSources | Unset):
        over_limit (list[str] | Unset):
        dimensions (CommercialStatusDimensions | Unset):
        next_change_at (datetime.datetime | Unset):
    """

    tenant_id: str | Unset = UNSET
    enforced: bool | Unset = UNSET
    state: str | Unset = UNSET
    version: str | Unset = UNSET
    plan_id: str | Unset = UNSET
    plan_key: str | Unset = UNSET
    plan_name: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    period_start: datetime.datetime | Unset = UNSET
    period_end: datetime.datetime | Unset = UNSET
    limits: CommercialStatusLimits | Unset = UNSET
    current: CommercialStatusCurrent | Unset = UNSET
    reserved: CommercialStatusReserved | Unset = UNSET
    sources: CommercialStatusSources | Unset = UNSET
    over_limit: list[str] | Unset = UNSET
    dimensions: CommercialStatusDimensions | Unset = UNSET
    next_change_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        enforced = self.enforced

        state = self.state

        version = self.version

        plan_id = self.plan_id

        plan_key = self.plan_key

        plan_name = self.plan_name

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        current: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current, Unset):
            current = self.current.to_dict()

        reserved: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reserved, Unset):
            reserved = self.reserved.to_dict()

        sources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = self.sources.to_dict()

        over_limit: list[str] | Unset = UNSET
        if not isinstance(self.over_limit, Unset):
            over_limit = self.over_limit

        dimensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dimensions, Unset):
            dimensions = self.dimensions.to_dict()

        next_change_at: str | Unset = UNSET
        if not isinstance(self.next_change_at, Unset):
            next_change_at = self.next_change_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if enforced is not UNSET:
            field_dict["enforced"] = enforced
        if state is not UNSET:
            field_dict["state"] = state
        if version is not UNSET:
            field_dict["version"] = version
        if plan_id is not UNSET:
            field_dict["plan_id"] = plan_id
        if plan_key is not UNSET:
            field_dict["plan_key"] = plan_key
        if plan_name is not UNSET:
            field_dict["plan_name"] = plan_name
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if period_start is not UNSET:
            field_dict["period_start"] = period_start
        if period_end is not UNSET:
            field_dict["period_end"] = period_end
        if limits is not UNSET:
            field_dict["limits"] = limits
        if current is not UNSET:
            field_dict["current"] = current
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if sources is not UNSET:
            field_dict["sources"] = sources
        if over_limit is not UNSET:
            field_dict["over_limit"] = over_limit
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if next_change_at is not UNSET:
            field_dict["next_change_at"] = next_change_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commercial_status_current import CommercialStatusCurrent
        from ..models.commercial_status_dimensions import CommercialStatusDimensions
        from ..models.commercial_status_limits import CommercialStatusLimits
        from ..models.commercial_status_reserved import CommercialStatusReserved
        from ..models.commercial_status_sources import CommercialStatusSources

        d = dict(src_dict)
        tenant_id = d.pop("tenant_id", UNSET)

        enforced = d.pop("enforced", UNSET)

        state = d.pop("state", UNSET)

        version = d.pop("version", UNSET)

        plan_id = d.pop("plan_id", UNSET)

        plan_key = d.pop("plan_key", UNSET)

        plan_name = d.pop("plan_name", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        _period_start = d.pop("period_start", UNSET)
        period_start: datetime.datetime | Unset
        if isinstance(_period_start, Unset):
            period_start = UNSET
        else:
            period_start = isoparse(_period_start)

        _period_end = d.pop("period_end", UNSET)
        period_end: datetime.datetime | Unset
        if isinstance(_period_end, Unset):
            period_end = UNSET
        else:
            period_end = isoparse(_period_end)

        _limits = d.pop("limits", UNSET)
        limits: CommercialStatusLimits | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = CommercialStatusLimits.from_dict(_limits)

        _current = d.pop("current", UNSET)
        current: CommercialStatusCurrent | Unset
        if isinstance(_current, Unset):
            current = UNSET
        else:
            current = CommercialStatusCurrent.from_dict(_current)

        _reserved = d.pop("reserved", UNSET)
        reserved: CommercialStatusReserved | Unset
        if isinstance(_reserved, Unset):
            reserved = UNSET
        else:
            reserved = CommercialStatusReserved.from_dict(_reserved)

        _sources = d.pop("sources", UNSET)
        sources: CommercialStatusSources | Unset
        if isinstance(_sources, Unset):
            sources = UNSET
        else:
            sources = CommercialStatusSources.from_dict(_sources)

        over_limit = cast(list[str], d.pop("over_limit", UNSET))

        _dimensions = d.pop("dimensions", UNSET)
        dimensions: CommercialStatusDimensions | Unset
        if isinstance(_dimensions, Unset):
            dimensions = UNSET
        else:
            dimensions = CommercialStatusDimensions.from_dict(_dimensions)

        _next_change_at = d.pop("next_change_at", UNSET)
        next_change_at: datetime.datetime | Unset
        if isinstance(_next_change_at, Unset):
            next_change_at = UNSET
        else:
            next_change_at = isoparse(_next_change_at)

        commercial_status = cls(
            tenant_id=tenant_id,
            enforced=enforced,
            state=state,
            version=version,
            plan_id=plan_id,
            plan_key=plan_key,
            plan_name=plan_name,
            expires_at=expires_at,
            period_start=period_start,
            period_end=period_end,
            limits=limits,
            current=current,
            reserved=reserved,
            sources=sources,
            over_limit=over_limit,
            dimensions=dimensions,
            next_change_at=next_change_at,
        )

        commercial_status.additional_properties = d
        return commercial_status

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
