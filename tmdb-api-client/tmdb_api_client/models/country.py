from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Country")


@_attrs_define
class Country:
    """
    Attributes:
        iso_3166_1 (str): [ISO 3166-1 alpha-2 code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)
        english_name (str):
        native_name (str | Unset):
    """

    iso_3166_1: str
    english_name: str
    native_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        iso_3166_1 = self.iso_3166_1

        english_name = self.english_name

        native_name = self.native_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "iso_3166_1": iso_3166_1,
                "english_name": english_name,
            }
        )
        if native_name is not UNSET:
            field_dict["native_name"] = native_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        iso_3166_1 = d.pop("iso_3166_1")

        english_name = d.pop("english_name")

        native_name = d.pop("native_name", UNSET)

        country = cls(
            iso_3166_1=iso_3166_1,
            english_name=english_name,
            native_name=native_name,
        )

        return country
