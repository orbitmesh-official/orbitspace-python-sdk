from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workspace import Workspace
    from ..models.workspace_agent_binding import WorkspaceAgentBinding
    from ..models.workspace_delegation_grant import WorkspaceDelegationGrant


T = TypeVar("T", bound="WorkspaceDelegationParticipant")


@_attrs_define
class WorkspaceDelegationParticipant:
    """
    Attributes:
        grant (WorkspaceDelegationGrant | Unset): Explicit target-Workspace consent for one stable Agent binding. Zero
            budget
             values mean unlimited; each child Delegation may only narrow these bounds.
        workspace (Workspace | Unset):
        binding (WorkspaceAgentBinding | Unset):
    """

    grant: WorkspaceDelegationGrant | Unset = UNSET
    workspace: Workspace | Unset = UNSET
    binding: WorkspaceAgentBinding | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.grant, Unset):
            grant = self.grant.to_dict()

        workspace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workspace, Unset):
            workspace = self.workspace.to_dict()

        binding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.binding, Unset):
            binding = self.binding.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if grant is not UNSET:
            field_dict["grant"] = grant
        if workspace is not UNSET:
            field_dict["workspace"] = workspace
        if binding is not UNSET:
            field_dict["binding"] = binding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workspace import Workspace
        from ..models.workspace_agent_binding import WorkspaceAgentBinding
        from ..models.workspace_delegation_grant import WorkspaceDelegationGrant

        d = dict(src_dict)
        _grant = d.pop("grant", UNSET)
        grant: WorkspaceDelegationGrant | Unset
        if isinstance(_grant, Unset):
            grant = UNSET
        else:
            grant = WorkspaceDelegationGrant.from_dict(_grant)

        _workspace = d.pop("workspace", UNSET)
        workspace: Workspace | Unset
        if isinstance(_workspace, Unset):
            workspace = UNSET
        else:
            workspace = Workspace.from_dict(_workspace)

        _binding = d.pop("binding", UNSET)
        binding: WorkspaceAgentBinding | Unset
        if isinstance(_binding, Unset):
            binding = UNSET
        else:
            binding = WorkspaceAgentBinding.from_dict(_binding)

        workspace_delegation_participant = cls(
            grant=grant,
            workspace=workspace,
            binding=binding,
        )

        workspace_delegation_participant.additional_properties = d
        return workspace_delegation_participant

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
