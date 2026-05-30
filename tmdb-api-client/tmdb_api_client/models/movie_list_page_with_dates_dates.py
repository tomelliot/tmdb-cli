from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="MovieListPageWithDatesDates")


@_attrs_define
class MovieListPageWithDatesDates:
    """
    Attributes:
        maximum (datetime.date):
        minimum (datetime.date):
    """

    maximum: datetime.date
    minimum: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        maximum = self.maximum.isoformat()

        minimum = self.minimum.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "maximum": maximum,
                "minimum": minimum,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        maximum = isoparse(d.pop("maximum")).date()

        minimum = isoparse(d.pop("minimum")).date()

        movie_list_page_with_dates_dates = cls(
            maximum=maximum,
            minimum=minimum,
        )

        movie_list_page_with_dates_dates.additional_properties = d
        return movie_list_page_with_dates_dates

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
