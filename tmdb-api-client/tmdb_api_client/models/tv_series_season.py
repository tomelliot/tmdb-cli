from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TvSeriesSeason")


@_attrs_define
class TvSeriesSeason:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        air_date (datetime.date | Unset):
        overview (str | Unset):
        poster_path (str | Unset):
        season_number (int | Unset):
        vote_average (float | Unset):
        episode_count (int | Unset):
    """

    id: int
    name: str
    air_date: datetime.date | Unset = UNSET
    overview: str | Unset = UNSET
    poster_path: str | Unset = UNSET
    season_number: int | Unset = UNSET
    vote_average: float | Unset = UNSET
    episode_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        air_date: str | Unset = UNSET
        if not isinstance(self.air_date, Unset):
            air_date = self.air_date.isoformat()

        overview = self.overview

        poster_path = self.poster_path

        season_number = self.season_number

        vote_average = self.vote_average

        episode_count = self.episode_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if air_date is not UNSET:
            field_dict["air_date"] = air_date
        if overview is not UNSET:
            field_dict["overview"] = overview
        if poster_path is not UNSET:
            field_dict["poster_path"] = poster_path
        if season_number is not UNSET:
            field_dict["season_number"] = season_number
        if vote_average is not UNSET:
            field_dict["vote_average"] = vote_average
        if episode_count is not UNSET:
            field_dict["episode_count"] = episode_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        _air_date = d.pop("air_date", UNSET)
        air_date: datetime.date | Unset
        if isinstance(_air_date, Unset):
            air_date = UNSET
        else:
            air_date = isoparse(_air_date).date()

        overview = d.pop("overview", UNSET)

        poster_path = d.pop("poster_path", UNSET)

        season_number = d.pop("season_number", UNSET)

        vote_average = d.pop("vote_average", UNSET)

        episode_count = d.pop("episode_count", UNSET)

        tv_series_season = cls(
            id=id,
            name=name,
            air_date=air_date,
            overview=overview,
            poster_path=poster_path,
            season_number=season_number,
            vote_average=vote_average,
            episode_count=episode_count,
        )

        return tv_series_season
