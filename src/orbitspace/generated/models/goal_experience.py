from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.goal import Goal
    from ..models.goal_experience_snapshot import GoalExperienceSnapshot


T = TypeVar("T", bound="GoalExperience")


@_attrs_define
class GoalExperience:
    """
    Attributes:
        goal (Goal | Unset):
        snapshot (GoalExperienceSnapshot | Unset):
        last_event_sequence (str | Unset):
        phase (str | Unset):
        deep_link (str | Unset):
        event_stream_url (str | Unset):
    """

    goal: Goal | Unset = UNSET
    snapshot: GoalExperienceSnapshot | Unset = UNSET
    last_event_sequence: str | Unset = UNSET
    phase: str | Unset = UNSET
    deep_link: str | Unset = UNSET
    event_stream_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        goal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.goal, Unset):
            goal = self.goal.to_dict()

        snapshot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.snapshot, Unset):
            snapshot = self.snapshot.to_dict()

        last_event_sequence = self.last_event_sequence

        phase = self.phase

        deep_link = self.deep_link

        event_stream_url = self.event_stream_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if goal is not UNSET:
            field_dict["goal"] = goal
        if snapshot is not UNSET:
            field_dict["snapshot"] = snapshot
        if last_event_sequence is not UNSET:
            field_dict["last_event_sequence"] = last_event_sequence
        if phase is not UNSET:
            field_dict["phase"] = phase
        if deep_link is not UNSET:
            field_dict["deep_link"] = deep_link
        if event_stream_url is not UNSET:
            field_dict["event_stream_url"] = event_stream_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal import Goal
        from ..models.goal_experience_snapshot import GoalExperienceSnapshot

        d = dict(src_dict)
        _goal = d.pop("goal", UNSET)
        goal: Goal | Unset
        if isinstance(_goal, Unset):
            goal = UNSET
        else:
            goal = Goal.from_dict(_goal)

        _snapshot = d.pop("snapshot", UNSET)
        snapshot: GoalExperienceSnapshot | Unset
        if isinstance(_snapshot, Unset):
            snapshot = UNSET
        else:
            snapshot = GoalExperienceSnapshot.from_dict(_snapshot)

        last_event_sequence = d.pop("last_event_sequence", UNSET)

        phase = d.pop("phase", UNSET)

        deep_link = d.pop("deep_link", UNSET)

        event_stream_url = d.pop("event_stream_url", UNSET)

        goal_experience = cls(
            goal=goal,
            snapshot=snapshot,
            last_event_sequence=last_event_sequence,
            phase=phase,
            deep_link=deep_link,
            event_stream_url=event_stream_url,
        )

        goal_experience.additional_properties = d
        return goal_experience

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
