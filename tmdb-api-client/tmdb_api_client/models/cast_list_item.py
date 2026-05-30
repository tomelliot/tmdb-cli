from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CastListItem")


@_attrs_define
class CastListItem:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        credit_id (str | Unset):
        original_name (str | Unset):
        gender (int | Unset):
        profile_path (str | Unset):
        adult (bool | Unset):
        known_for_department (str | Unset):
        popularity (float | Unset):
        cast_id (int | Unset):
        character (str | Unset):
        order (int | Unset):
    """

    id: int
    name: str
    credit_id: str | Unset = UNSET
    original_name: str | Unset = UNSET
    gender: int | Unset = UNSET
    profile_path: str | Unset = UNSET
    adult: bool | Unset = UNSET
    known_for_department: str | Unset = UNSET
    popularity: float | Unset = UNSET
    cast_id: int | Unset = UNSET
    character: str | Unset = UNSET
    order: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        credit_id = self.credit_id

        original_name = self.original_name

        gender = self.gender

        profile_path = self.profile_path

        adult = self.adult

        known_for_department = self.known_for_department

        popularity = self.popularity

        cast_id = self.cast_id

        character = self.character

        order = self.order

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if credit_id is not UNSET:
            field_dict["credit_id"] = credit_id
        if original_name is not UNSET:
            field_dict["original_name"] = original_name
        if gender is not UNSET:
            field_dict["gender"] = gender
        if profile_path is not UNSET:
            field_dict["profile_path"] = profile_path
        if adult is not UNSET:
            field_dict["adult"] = adult
        if known_for_department is not UNSET:
            field_dict["known_for_department"] = known_for_department
        if popularity is not UNSET:
            field_dict["popularity"] = popularity
        if cast_id is not UNSET:
            field_dict["cast_id"] = cast_id
        if character is not UNSET:
            field_dict["character"] = character
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        credit_id = d.pop("credit_id", UNSET)

        original_name = d.pop("original_name", UNSET)

        gender = d.pop("gender", UNSET)

        profile_path = d.pop("profile_path", UNSET)

        adult = d.pop("adult", UNSET)

        known_for_department = d.pop("known_for_department", UNSET)

        popularity = d.pop("popularity", UNSET)

        cast_id = d.pop("cast_id", UNSET)

        character = d.pop("character", UNSET)

        order = d.pop("order", UNSET)

        cast_list_item = cls(
            id=id,
            name=name,
            credit_id=credit_id,
            original_name=original_name,
            gender=gender,
            profile_path=profile_path,
            adult=adult,
            known_for_department=known_for_department,
            popularity=popularity,
            cast_id=cast_id,
            character=character,
            order=order,
        )

        return cast_list_item
