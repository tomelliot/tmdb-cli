from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TvSeriesEpisode")


@_attrs_define
class TvSeriesEpisode:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        air_date (datetime.date | Unset):
        episode_number (int | Unset):
        overview (str | Unset):
        production_code (str | Unset):
        runtime (int | Unset):
        season_number (int | Unset):
        still_path (str | Unset):
        vote_average (float | Unset):
        vote_count (int | Unset):
        episode_type (str | Unset):
        show_id (int | Unset):
    """

    id: int
    name: str
    air_date: datetime.date | Unset = UNSET
    episode_number: int | Unset = UNSET
    overview: str | Unset = UNSET
    production_code: str | Unset = UNSET
    runtime: int | Unset = UNSET
    season_number: int | Unset = UNSET
    still_path: str | Unset = UNSET
    vote_average: float | Unset = UNSET
    vote_count: int | Unset = UNSET
    episode_type: str | Unset = UNSET
    show_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        air_date: str | Unset = UNSET
        if not isinstance(self.air_date, Unset):
            air_date = self.air_date.isoformat()

        episode_number = self.episode_number

        overview = self.overview

        production_code = self.production_code

        runtime = self.runtime

        season_number = self.season_number

        still_path = self.still_path

        vote_average = self.vote_average

        vote_count = self.vote_count

        episode_type = self.episode_type

        show_id = self.show_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if air_date is not UNSET:
            field_dict["air_date"] = air_date
        if episode_number is not UNSET:
            field_dict["episode_number"] = episode_number
        if overview is not UNSET:
            field_dict["overview"] = overview
        if production_code is not UNSET:
            field_dict["production_code"] = production_code
        if runtime is not UNSET:
            field_dict["runtime"] = runtime
        if season_number is not UNSET:
            field_dict["season_number"] = season_number
        if still_path is not UNSET:
            field_dict["still_path"] = still_path
        if vote_average is not UNSET:
            field_dict["vote_average"] = vote_average
        if vote_count is not UNSET:
            field_dict["vote_count"] = vote_count
        if episode_type is not UNSET:
            field_dict["episode_type"] = episode_type
        if show_id is not UNSET:
            field_dict["show_id"] = show_id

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

        episode_number = d.pop("episode_number", UNSET)

        overview = d.pop("overview", UNSET)

        production_code = d.pop("production_code", UNSET)

        runtime = d.pop("runtime", UNSET)

        season_number = d.pop("season_number", UNSET)

        still_path = d.pop("still_path", UNSET)

        vote_average = d.pop("vote_average", UNSET)

        vote_count = d.pop("vote_count", UNSET)

        episode_type = d.pop("episode_type", UNSET)

        show_id = d.pop("show_id", UNSET)

        tv_series_episode = cls(
            id=id,
            name=name,
            air_date=air_date,
            episode_number=episode_number,
            overview=overview,
            production_code=production_code,
            runtime=runtime,
            season_number=season_number,
            still_path=still_path,
            vote_average=vote_average,
            vote_count=vote_count,
            episode_type=episode_type,
            show_id=show_id,
        )

        return tv_series_episode
