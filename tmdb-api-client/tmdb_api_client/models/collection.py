from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType


T = TypeVar("T", bound="Collection")


@_attrs_define
class Collection:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        poster_path (str):
        backdrop_path (str):
        overview (str):
        parts (list[MovieListItemWithMediaType]):
    """

    id: int
    name: str
    poster_path: str
    backdrop_path: str
    overview: str
    parts: list[MovieListItemWithMediaType]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        poster_path = self.poster_path

        backdrop_path = self.backdrop_path

        overview = self.overview

        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "poster_path": poster_path,
                "backdrop_path": backdrop_path,
                "overview": overview,
                "parts": parts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        poster_path = d.pop("poster_path")

        backdrop_path = d.pop("backdrop_path")

        overview = d.pop("overview")

        parts = []
        _parts = d.pop("parts")
        for parts_item_data in _parts:
            parts_item = MovieListItemWithMediaType.from_dict(parts_item_data)

            parts.append(parts_item)

        collection = cls(
            id=id,
            name=name,
            poster_path=poster_path,
            backdrop_path=backdrop_path,
            overview=overview,
            parts=parts,
        )

        collection.additional_properties = d
        return collection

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
