from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Creator")


@_attrs_define
class Creator:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        credit_id (str | Unset):
        original_name (str | Unset):
        gender (int | Unset):
        profile_path (str | Unset):
    """

    id: int
    name: str
    credit_id: str | Unset = UNSET
    original_name: str | Unset = UNSET
    gender: int | Unset = UNSET
    profile_path: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        credit_id = self.credit_id

        original_name = self.original_name

        gender = self.gender

        profile_path = self.profile_path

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

        creator = cls(
            id=id,
            name=name,
            credit_id=credit_id,
            original_name=original_name,
            gender=gender,
            profile_path=profile_path,
        )

        return creator
