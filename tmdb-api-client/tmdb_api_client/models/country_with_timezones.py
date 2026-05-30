from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CountryWithTimezones")


@_attrs_define
class CountryWithTimezones:
    """
    Attributes:
        iso_3166_1 (str): [ISO 3166-1 alpha-2 code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)
        zones (list[str]):
    """

    iso_3166_1: str
    zones: list[str]

    def to_dict(self) -> dict[str, Any]:
        iso_3166_1 = self.iso_3166_1

        zones = self.zones

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "iso_3166_1": iso_3166_1,
                "zones": zones,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        iso_3166_1 = d.pop("iso_3166_1")

        zones = cast(list[str], d.pop("zones"))

        country_with_timezones = cls(
            iso_3166_1=iso_3166_1,
            zones=zones,
        )

        return country_with_timezones
