from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.collection_base import CollectionBase
    from ..models.credits_ import Credits
    from ..models.language import Language
    from ..models.movie_keyword_list import MovieKeywordList
    from ..models.movie_list_page import MovieListPage
    from ..models.multi_list_page import MultiListPage
    from ..models.object_ import Object
    from ..models.organization_base import OrganizationBase
    from ..models.production_country import ProductionCountry


T = TypeVar("T", bound="Movie")


@_attrs_define
class Movie:
    """
    Attributes:
        id (int):
        title (str):
        original_language (str):
        original_title (str):
        adult (bool | Unset):
        backdrop_path (str | Unset):
        belongs_to_collection (CollectionBase | Unset):
        budget (int | Unset):
        genres (list[Object] | Unset):
        homepage (str | Unset):
        imdb_id (str | Unset):
        origin_country (list[str] | Unset):
        overview (str | Unset):
        popularity (float | Unset):
        poster_path (str | Unset):
        production_companies (list[OrganizationBase] | Unset):
        production_countries (list[ProductionCountry] | Unset):
        release_date (datetime.date | Unset):
        revenue (int | Unset):
        runtime (int | Unset):
        spoken_languages (list[Language] | Unset):
        status (str | Unset):
        tagline (str | Unset):
        video (bool | Unset):
        vote_average (float | Unset):
        vote_count (int | Unset):
        credits_ (Credits | Unset):
        keywords (MovieKeywordList | Unset):
        recommendations (MultiListPage | Unset):
        similar (MovieListPage | Unset):
    """

    id: int
    title: str
    original_language: str
    original_title: str
    adult: bool | Unset = UNSET
    backdrop_path: str | Unset = UNSET
    belongs_to_collection: CollectionBase | Unset = UNSET
    budget: int | Unset = UNSET
    genres: list[Object] | Unset = UNSET
    homepage: str | Unset = UNSET
    imdb_id: str | Unset = UNSET
    origin_country: list[str] | Unset = UNSET
    overview: str | Unset = UNSET
    popularity: float | Unset = UNSET
    poster_path: str | Unset = UNSET
    production_companies: list[OrganizationBase] | Unset = UNSET
    production_countries: list[ProductionCountry] | Unset = UNSET
    release_date: datetime.date | Unset = UNSET
    revenue: int | Unset = UNSET
    runtime: int | Unset = UNSET
    spoken_languages: list[Language] | Unset = UNSET
    status: str | Unset = UNSET
    tagline: str | Unset = UNSET
    video: bool | Unset = UNSET
    vote_average: float | Unset = UNSET
    vote_count: int | Unset = UNSET
    credits_: Credits | Unset = UNSET
    keywords: MovieKeywordList | Unset = UNSET
    recommendations: MultiListPage | Unset = UNSET
    similar: MovieListPage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        original_language = self.original_language

        original_title = self.original_title

        adult = self.adult

        backdrop_path = self.backdrop_path

        belongs_to_collection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.belongs_to_collection, Unset):
            belongs_to_collection = self.belongs_to_collection.to_dict()

        budget = self.budget

        genres: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.genres, Unset):
            genres = []
            for genres_item_data in self.genres:
                genres_item = genres_item_data.to_dict()
                genres.append(genres_item)

        homepage = self.homepage

        imdb_id = self.imdb_id

        origin_country: list[str] | Unset = UNSET
        if not isinstance(self.origin_country, Unset):
            origin_country = self.origin_country

        overview = self.overview

        popularity = self.popularity

        poster_path = self.poster_path

        production_companies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.production_companies, Unset):
            production_companies = []
            for production_companies_item_data in self.production_companies:
                production_companies_item = production_companies_item_data.to_dict()
                production_companies.append(production_companies_item)

        production_countries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.production_countries, Unset):
            production_countries = []
            for production_countries_item_data in self.production_countries:
                production_countries_item = production_countries_item_data.to_dict()
                production_countries.append(production_countries_item)

        release_date: str | Unset = UNSET
        if not isinstance(self.release_date, Unset):
            release_date = self.release_date.isoformat()

        revenue = self.revenue

        runtime = self.runtime

        spoken_languages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.spoken_languages, Unset):
            spoken_languages = []
            for spoken_languages_item_data in self.spoken_languages:
                spoken_languages_item = spoken_languages_item_data.to_dict()
                spoken_languages.append(spoken_languages_item)

        status = self.status

        tagline = self.tagline

        video = self.video

        vote_average = self.vote_average

        vote_count = self.vote_count

        credits_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credits_, Unset):
            credits_ = self.credits_.to_dict()

        keywords: dict[str, Any] | Unset = UNSET
        if not isinstance(self.keywords, Unset):
            keywords = self.keywords.to_dict()

        recommendations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recommendations, Unset):
            recommendations = self.recommendations.to_dict()

        similar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.similar, Unset):
            similar = self.similar.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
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
        if belongs_to_collection is not UNSET:
            field_dict["belongs_to_collection"] = belongs_to_collection
        if budget is not UNSET:
            field_dict["budget"] = budget
        if genres is not UNSET:
            field_dict["genres"] = genres
        if homepage is not UNSET:
            field_dict["homepage"] = homepage
        if imdb_id is not UNSET:
            field_dict["imdb_id"] = imdb_id
        if origin_country is not UNSET:
            field_dict["origin_country"] = origin_country
        if overview is not UNSET:
            field_dict["overview"] = overview
        if popularity is not UNSET:
            field_dict["popularity"] = popularity
        if poster_path is not UNSET:
            field_dict["poster_path"] = poster_path
        if production_companies is not UNSET:
            field_dict["production_companies"] = production_companies
        if production_countries is not UNSET:
            field_dict["production_countries"] = production_countries
        if release_date is not UNSET:
            field_dict["release_date"] = release_date
        if revenue is not UNSET:
            field_dict["revenue"] = revenue
        if runtime is not UNSET:
            field_dict["runtime"] = runtime
        if spoken_languages is not UNSET:
            field_dict["spoken_languages"] = spoken_languages
        if status is not UNSET:
            field_dict["status"] = status
        if tagline is not UNSET:
            field_dict["tagline"] = tagline
        if video is not UNSET:
            field_dict["video"] = video
        if vote_average is not UNSET:
            field_dict["vote_average"] = vote_average
        if vote_count is not UNSET:
            field_dict["vote_count"] = vote_count
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if recommendations is not UNSET:
            field_dict["recommendations"] = recommendations
        if similar is not UNSET:
            field_dict["similar"] = similar

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.collection_base import CollectionBase
        from ..models.credits_ import Credits
        from ..models.language import Language
        from ..models.movie_keyword_list import MovieKeywordList
        from ..models.movie_list_page import MovieListPage
        from ..models.multi_list_page import MultiListPage
        from ..models.object_ import Object
        from ..models.organization_base import OrganizationBase
        from ..models.production_country import ProductionCountry

        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        original_language = d.pop("original_language")

        original_title = d.pop("original_title")

        adult = d.pop("adult", UNSET)

        backdrop_path = d.pop("backdrop_path", UNSET)

        _belongs_to_collection = d.pop("belongs_to_collection", UNSET)
        belongs_to_collection: CollectionBase | Unset
        if isinstance(_belongs_to_collection, Unset):
            belongs_to_collection = UNSET
        else:
            belongs_to_collection = CollectionBase.from_dict(_belongs_to_collection)

        budget = d.pop("budget", UNSET)

        _genres = d.pop("genres", UNSET)
        genres: list[Object] | Unset = UNSET
        if _genres is not UNSET:
            genres = []
            for genres_item_data in _genres:
                genres_item = Object.from_dict(genres_item_data)

                genres.append(genres_item)

        homepage = d.pop("homepage", UNSET)

        imdb_id = d.pop("imdb_id", UNSET)

        origin_country = cast(list[str], d.pop("origin_country", UNSET))

        overview = d.pop("overview", UNSET)

        popularity = d.pop("popularity", UNSET)

        poster_path = d.pop("poster_path", UNSET)

        _production_companies = d.pop("production_companies", UNSET)
        production_companies: list[OrganizationBase] | Unset = UNSET
        if _production_companies is not UNSET:
            production_companies = []
            for production_companies_item_data in _production_companies:
                production_companies_item = OrganizationBase.from_dict(production_companies_item_data)

                production_companies.append(production_companies_item)

        _production_countries = d.pop("production_countries", UNSET)
        production_countries: list[ProductionCountry] | Unset = UNSET
        if _production_countries is not UNSET:
            production_countries = []
            for production_countries_item_data in _production_countries:
                production_countries_item = ProductionCountry.from_dict(production_countries_item_data)

                production_countries.append(production_countries_item)

        _release_date = d.pop("release_date", UNSET)
        release_date: datetime.date | Unset
        if isinstance(_release_date, Unset):
            release_date = UNSET
        else:
            release_date = isoparse(_release_date).date()

        revenue = d.pop("revenue", UNSET)

        runtime = d.pop("runtime", UNSET)

        _spoken_languages = d.pop("spoken_languages", UNSET)
        spoken_languages: list[Language] | Unset = UNSET
        if _spoken_languages is not UNSET:
            spoken_languages = []
            for spoken_languages_item_data in _spoken_languages:
                spoken_languages_item = Language.from_dict(spoken_languages_item_data)

                spoken_languages.append(spoken_languages_item)

        status = d.pop("status", UNSET)

        tagline = d.pop("tagline", UNSET)

        video = d.pop("video", UNSET)

        vote_average = d.pop("vote_average", UNSET)

        vote_count = d.pop("vote_count", UNSET)

        _credits_ = d.pop("credits", UNSET)
        credits_: Credits | Unset
        if isinstance(_credits_, Unset):
            credits_ = UNSET
        else:
            credits_ = Credits.from_dict(_credits_)

        _keywords = d.pop("keywords", UNSET)
        keywords: MovieKeywordList | Unset
        if isinstance(_keywords, Unset):
            keywords = UNSET
        else:
            keywords = MovieKeywordList.from_dict(_keywords)

        _recommendations = d.pop("recommendations", UNSET)
        recommendations: MultiListPage | Unset
        if isinstance(_recommendations, Unset):
            recommendations = UNSET
        else:
            recommendations = MultiListPage.from_dict(_recommendations)

        _similar = d.pop("similar", UNSET)
        similar: MovieListPage | Unset
        if isinstance(_similar, Unset):
            similar = UNSET
        else:
            similar = MovieListPage.from_dict(_similar)

        movie = cls(
            id=id,
            title=title,
            original_language=original_language,
            original_title=original_title,
            adult=adult,
            backdrop_path=backdrop_path,
            belongs_to_collection=belongs_to_collection,
            budget=budget,
            genres=genres,
            homepage=homepage,
            imdb_id=imdb_id,
            origin_country=origin_country,
            overview=overview,
            popularity=popularity,
            poster_path=poster_path,
            production_companies=production_companies,
            production_countries=production_countries,
            release_date=release_date,
            revenue=revenue,
            runtime=runtime,
            spoken_languages=spoken_languages,
            status=status,
            tagline=tagline,
            video=video,
            vote_average=vote_average,
            vote_count=vote_count,
            credits_=credits_,
            keywords=keywords,
            recommendations=recommendations,
            similar=similar,
        )

        movie.additional_properties = d
        return movie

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
