from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.media_media_type import MediaMediaType
from ..types import UNSET, Unset

T = TypeVar("T", bound="MovieListItemWithMediaType")


@_attrs_define
class MovieListItemWithMediaType:
    """
    Attributes:
        media_type (MediaMediaType):
        id (int):
        title (str):
        original_language (str):
        original_title (str):
        adult (bool | Unset):
        backdrop_path (str | Unset):
        genre_ids (list[int] | Unset):
        overview (str | Unset):
        popularity (float | Unset):
        poster_path (str | Unset):
        release_date (datetime.date | Unset):
        video (bool | Unset):
        vote_average (float | Unset):
        vote_count (int | Unset):
    """

    media_type: MediaMediaType
    id: int
    title: str
    original_language: str
    original_title: str
    adult: bool | Unset = UNSET
    backdrop_path: str | Unset = UNSET
    genre_ids: list[int] | Unset = UNSET
    overview: str | Unset = UNSET
    popularity: float | Unset = UNSET
    poster_path: str | Unset = UNSET
    release_date: datetime.date | Unset = UNSET
    video: bool | Unset = UNSET
    vote_average: float | Unset = UNSET
    vote_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media_type = self.media_type.value

        id = self.id

        title = self.title

        original_language = self.original_language

        original_title = self.original_title

        adult = self.adult

        backdrop_path = self.backdrop_path

        genre_ids: list[int] | Unset = UNSET
        if not isinstance(self.genre_ids, Unset):
            genre_ids = self.genre_ids

        overview = self.overview

        popularity = self.popularity

        poster_path = self.poster_path

        release_date: str | Unset = UNSET
        if not isinstance(self.release_date, Unset):
            release_date = self.release_date.isoformat()

        video = self.video

        vote_average = self.vote_average

        vote_count = self.vote_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "media_type": media_type,
                "id": id,
                "title": title,
                "original_language": original_language,
                "original_title": original_title,
            }
        )
        if adult is not UNSET:
            field_dict["adult"] = adult
        if backdrop_path is not UNSET:
            field_dict["backdrop_path"] = backdrop_path
        if genre_ids is not UNSET:
            field_dict["genre_ids"] = genre_ids
        if overview is not UNSET:
            field_dict["overview"] = overview
        if popularity is not UNSET:
            field_dict["popularity"] = popularity
        if poster_path is not UNSET:
            field_dict["poster_path"] = poster_path
        if release_date is not UNSET:
            field_dict["release_date"] = release_date
        if video is not UNSET:
            field_dict["video"] = video
        if vote_average is not UNSET:
            field_dict["vote_average"] = vote_average
        if vote_count is not UNSET:
            field_dict["vote_count"] = vote_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        media_type = MediaMediaType(d.pop("media_type"))

        id = d.pop("id")

        title = d.pop("title")

        original_language = d.pop("original_language")

        original_title = d.pop("original_title")

        adult = d.pop("adult", UNSET)

        backdrop_path = d.pop("backdrop_path", UNSET)

        genre_ids = cast(list[int], d.pop("genre_ids", UNSET))

        overview = d.pop("overview", UNSET)

        popularity = d.pop("popularity", UNSET)

        poster_path = d.pop("poster_path", UNSET)

        _release_date = d.pop("release_date", UNSET)
        release_date: datetime.date | Unset
        if isinstance(_release_date, Unset):
            release_date = UNSET
        else:
            release_date = isoparse(_release_date).date()

        video = d.pop("video", UNSET)

        vote_average = d.pop("vote_average", UNSET)

        vote_count = d.pop("vote_count", UNSET)

        movie_list_item_with_media_type = cls(
            media_type=media_type,
            id=id,
            title=title,
            original_language=original_language,
            original_title=original_title,
            adult=adult,
            backdrop_path=backdrop_path,
            genre_ids=genre_ids,
            overview=overview,
            popularity=popularity,
            poster_path=poster_path,
            release_date=release_date,
            video=video,
            vote_average=vote_average,
            vote_count=vote_count,
        )

        movie_list_item_with_media_type.additional_properties = d
        return movie_list_item_with_media_type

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
