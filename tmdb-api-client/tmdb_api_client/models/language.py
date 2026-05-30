from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Language")


@_attrs_define
class Language:
    """
    Attributes:
        iso_639_1 (str): ISO 639-1 tag
        english_name (str):
        name (str | Unset):
    """

    iso_639_1: str
    english_name: str
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        iso_639_1 = self.iso_639_1

        english_name = self.english_name

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "iso_639_1": iso_639_1,
                "english_name": english_name,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        iso_639_1 = d.pop("iso_639_1")

        english_name = d.pop("english_name")

        name = d.pop("name", UNSET)

        language = cls(
            iso_639_1=iso_639_1,
            english_name=english_name,
            name=name,
        )

        return language
