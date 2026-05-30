from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CollectionListItem")


@_attrs_define
class CollectionListItem:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        poster_path (str):
        backdrop_path (str):
        original_language (str):
        original_name (str):
        adult (bool | Unset):
        overview (str | Unset):
    """

    id: int
    name: str
    poster_path: str
    backdrop_path: str
    original_language: str
    original_name: str
    adult: bool | Unset = UNSET
    overview: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        poster_path = self.poster_path

        backdrop_path = self.backdrop_path

        original_language = self.original_language

        original_name = self.original_name

        adult = self.adult

        overview = self.overview

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "poster_path": poster_path,
                "backdrop_path": backdrop_path,
                "original_language": original_language,
                "original_name": original_name,
            }
        )
        if adult is not UNSET:
            field_dict["adult"] = adult
        if overview is not UNSET:
            field_dict["overview"] = overview

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        poster_path = d.pop("poster_path")

        backdrop_path = d.pop("backdrop_path")

        original_language = d.pop("original_language")

        original_name = d.pop("original_name")

        adult = d.pop("adult", UNSET)

        overview = d.pop("overview", UNSET)

        collection_list_item = cls(
            id=id,
            name=name,
            poster_path=poster_path,
            backdrop_path=backdrop_path,
            original_language=original_language,
            original_name=original_name,
            adult=adult,
            overview=overview,
        )

        collection_list_item.additional_properties = d
        return collection_list_item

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
