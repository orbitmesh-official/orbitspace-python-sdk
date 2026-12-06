from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tenant_plan_summary import TenantPlanSummary


T = TypeVar("T", bound="TenantAccess")


@_attrs_define
class TenantAccess:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        locale (str | Unset): Empty inherits the browser locale, then English.
        role (str | Unset):
        membership_id (str | Unset):
        permissions (list[str] | Unset):
        slug (str | Unset): Globally unique short identifier; name is a non-unique display name. API resource references
            continue to use id (UUID).
        plan (TenantPlanSummary | Unset): Read-only team navigation metadata. This does not grant billing authority.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    locale: str | Unset = UNSET
    role: str | Unset = UNSET
    membership_id: str | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    slug: str | Unset = UNSET
    plan: TenantPlanSummary | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        locale = self.locale

        role = self.role

        membership_id = self.membership_id

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        slug = self.slug

        plan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if locale is not UNSET:
            field_dict["locale"] = locale
        if role is not UNSET:
            field_dict["role"] = role
        if membership_id is not UNSET:
            field_dict["membership_id"] = membership_id
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if slug is not UNSET:
            field_dict["slug"] = slug
        if plan is not UNSET:
            field_dict["plan"] = plan

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tenant_plan_summary import TenantPlanSummary

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        locale = d.pop("locale", UNSET)

        role = d.pop("role", UNSET)

        membership_id = d.pop("membership_id", UNSET)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        slug = d.pop("slug", UNSET)

        _plan = d.pop("plan", UNSET)
        plan: TenantPlanSummary | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = TenantPlanSummary.from_dict(_plan)

        tenant_access = cls(
            id=id,
            name=name,
            locale=locale,
            role=role,
            membership_id=membership_id,
            permissions=permissions,
            slug=slug,
            plan=plan,
        )

        tenant_access.additional_properties = d
        return tenant_access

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
