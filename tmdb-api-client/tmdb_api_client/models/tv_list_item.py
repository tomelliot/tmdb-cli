from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="TvListItem")


@_attrs_define
class TvListItem:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        original_language (str):
        original_name (str):
        adult (bool | Unset):
        backdrop_path (str | Unset):
        first_air_date (datetime.date | Unset):
        origin_country (list[str] | Unset):
        overview (str | Unset):
        popularity (float | Unset):
        poster_path (str | Unset):
        vote_average (float | Unset):
        vote_count (int | Unset):
        genre_ids (list[int] | Unset):
    """

    id: int
    name: str
    original_language: str
    original_name: str
    adult: bool | Unset = UNSET
    backdrop_path: str | Unset = UNSET
    first_air_date: datetime.date | Unset = UNSET
    origin_country: list[str] | Unset = UNSET
    overview: str | Unset = UNSET
    popularity: float | Unset = UNSET
    poster_path: str | Unset = UNSET
    vote_average: float | Unset = UNSET
    vote_count: int | Unset = UNSET
    genre_ids: list[int] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        original_language = self.original_language

        original_name = self.original_name

        adult = self.adult

        backdrop_path = self.backdrop_path

        first_air_date: str | Unset = UNSET
        if not isinstance(self.first_air_date, Unset):
            first_air_date = self.first_air_date.isoformat()

        origin_country: list[str] | Unset = UNSET
        if not isinstance(self.origin_country, Unset):
            origin_country = self.origin_country

        overview = self.overview

        popularity = self.popularity

        poster_path = self.poster_path

        vote_average = self.vote_average

        vote_count = self.vote_count

        genre_ids: list[int] | Unset = UNSET
        if not isinstance(self.genre_ids, Unset):
            genre_ids = self.genre_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "original_language": original_language,
                "original_name": original_name,
            }
        )
        if adult is not UNSET:
            field_dict["adult"] = adult
        if backdrop_path is not UNSET:
            field_dict["backdrop_path"] = backdrop_path
        if first_air_date is not UNSET:
            field_dict["first_air_date"] = first_air_date
        if origin_country is not UNSET:
            field_dict["origin_country"] = origin_country
        if overview is not UNSET:
            field_dict["overview"] = overview
        if popularity is not UNSET:
            field_dict["popularity"] = popularity
        if poster_path is not UNSET:
            field_dict["poster_path"] = poster_path
        if vote_average is not UNSET:
            field_dict["vote_average"] = vote_average
        if vote_count is not UNSET:
            field_dict["vote_count"] = vote_count
        if genre_ids is not UNSET:
            field_dict["genre_ids"] = genre_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        original_language = d.pop("original_language")

        original_name = d.pop("original_name")

        adult = d.pop("adult", UNSET)

        backdrop_path = d.pop("backdrop_path", UNSET)

        _first_air_date = d.pop("first_air_date", UNSET)
        first_air_date: datetime.date | Unset
        if isinstance(_first_air_date, Unset):
            first_air_date = UNSET
        else:
            first_air_date = isoparse(_first_air_date).date()

        origin_country = cast(list[str], d.pop("origin_country", UNSET))

        overview = d.pop("overview", UNSET)

        popularity = d.pop("popularity", UNSET)

        poster_path = d.pop("poster_path", UNSET)

        vote_average = d.pop("vote_average", UNSET)

        vote_count = d.pop("vote_count", UNSET)

        genre_ids = cast(list[int], d.pop("genre_ids", UNSET))

        tv_list_item = cls(
            id=id,
            name=name,
            original_language=original_language,
            original_name=original_name,
            adult=adult,
            backdrop_path=backdrop_path,
            first_air_date=first_air_date,
            origin_country=origin_country,
            overview=overview,
            popularity=popularity,
            poster_path=poster_path,
            vote_average=vote_average,
            vote_count=vote_count,
            genre_ids=genre_ids,
        )

        return tv_list_item
