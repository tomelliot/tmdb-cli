from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cast_list_item import CastListItem
    from ..models.crew_list_item import CrewListItem


T = TypeVar("T", bound="Credits")


@_attrs_define
class Credits:
    """
    Attributes:
        cast (list[CastListItem]):
        crew (list[CrewListItem]):
        id (int | Unset):
    """

    cast: list[CastListItem]
    crew: list[CrewListItem]
    id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cast = []
        for cast_item_data in self.cast:
            cast_item = cast_item_data.to_dict()
            cast.append(cast_item)

        crew = []
        for crew_item_data in self.crew:
            crew_item = crew_item_data.to_dict()
            crew.append(crew_item)

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cast": cast,
                "crew": crew,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cast_list_item import CastListItem
        from ..models.crew_list_item import CrewListItem

        d = dict(src_dict)
        cast = []
        _cast = d.pop("cast")
        for cast_item_data in _cast:
            cast_item = CastListItem.from_dict(cast_item_data)

            cast.append(cast_item)

        crew = []
        _crew = d.pop("crew")
        for crew_item_data in _crew:
            crew_item = CrewListItem.from_dict(crew_item_data)

            crew.append(crew_item)

        id = d.pop("id", UNSET)

        credits_ = cls(
            cast=cast,
            crew=crew,
            id=id,
        )

        credits_.additional_properties = d
        return credits_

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
