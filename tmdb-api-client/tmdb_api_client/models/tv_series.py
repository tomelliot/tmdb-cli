from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator import Creator
    from ..models.language import Language
    from ..models.multi_list_page import MultiListPage
    from ..models.object_ import Object
    from ..models.organization_base import OrganizationBase
    from ..models.production_country import ProductionCountry
    from ..models.tv_list_page import TvListPage
    from ..models.tv_series_episode import TvSeriesEpisode
    from ..models.tv_series_season import TvSeriesSeason


T = TypeVar("T", bound="TvSeries")


@_attrs_define
class TvSeries:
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
        created_by (list[Creator] | Unset):
        episode_run_time (Any | Unset):
        genres (list[Object] | Unset):
        homepage (str | Unset):
        in_production (bool | Unset):
        languages (list[str] | Unset):
        last_air_date (datetime.date | Unset):
        last_episode_to_air (TvSeriesEpisode | Unset):
        next_episode_to_air (TvSeriesEpisode | Unset):
        networks (list[OrganizationBase] | Unset):
        number_of_episodes (int | Unset):
        number_of_seasons (int | Unset):
        production_companies (list[OrganizationBase] | Unset):
        production_countries (list[ProductionCountry] | Unset):
        seasons (list[TvSeriesSeason] | Unset):
        spoken_languages (list[Language] | Unset):
        status (str | Unset):
        tagline (str | Unset):
        type_ (str | Unset):
        recommendations (MultiListPage | Unset):
        similar (TvListPage | Unset):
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
    created_by: list[Creator] | Unset = UNSET
    episode_run_time: Any | Unset = UNSET
    genres: list[Object] | Unset = UNSET
    homepage: str | Unset = UNSET
    in_production: bool | Unset = UNSET
    languages: list[str] | Unset = UNSET
    last_air_date: datetime.date | Unset = UNSET
    last_episode_to_air: TvSeriesEpisode | Unset = UNSET
    next_episode_to_air: TvSeriesEpisode | Unset = UNSET
    networks: list[OrganizationBase] | Unset = UNSET
    number_of_episodes: int | Unset = UNSET
    number_of_seasons: int | Unset = UNSET
    production_companies: list[OrganizationBase] | Unset = UNSET
    production_countries: list[ProductionCountry] | Unset = UNSET
    seasons: list[TvSeriesSeason] | Unset = UNSET
    spoken_languages: list[Language] | Unset = UNSET
    status: str | Unset = UNSET
    tagline: str | Unset = UNSET
    type_: str | Unset = UNSET
    recommendations: MultiListPage | Unset = UNSET
    similar: TvListPage | Unset = UNSET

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

        created_by: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = []
            for created_by_item_data in self.created_by:
                created_by_item = created_by_item_data.to_dict()
                created_by.append(created_by_item)

        episode_run_time = self.episode_run_time

        genres: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.genres, Unset):
            genres = []
            for genres_item_data in self.genres:
                genres_item = genres_item_data.to_dict()
                genres.append(genres_item)

        homepage = self.homepage

        in_production = self.in_production

        languages: list[str] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = self.languages

        last_air_date: str | Unset = UNSET
        if not isinstance(self.last_air_date, Unset):
            last_air_date = self.last_air_date.isoformat()

        last_episode_to_air: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_episode_to_air, Unset):
            last_episode_to_air = self.last_episode_to_air.to_dict()

        next_episode_to_air: dict[str, Any] | Unset = UNSET
        if not isinstance(self.next_episode_to_air, Unset):
            next_episode_to_air = self.next_episode_to_air.to_dict()

        networks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.networks, Unset):
            networks = []
            for networks_item_data in self.networks:
                networks_item = networks_item_data.to_dict()
                networks.append(networks_item)

        number_of_episodes = self.number_of_episodes

        number_of_seasons = self.number_of_seasons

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

        seasons: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.seasons, Unset):
            seasons = []
            for seasons_item_data in self.seasons:
                seasons_item = seasons_item_data.to_dict()
                seasons.append(seasons_item)

        spoken_languages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.spoken_languages, Unset):
            spoken_languages = []
            for spoken_languages_item_data in self.spoken_languages:
                spoken_languages_item = spoken_languages_item_data.to_dict()
                spoken_languages.append(spoken_languages_item)

        status = self.status

        tagline = self.tagline

        type_ = self.type_

        recommendations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recommendations, Unset):
            recommendations = self.recommendations.to_dict()

        similar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.similar, Unset):
            similar = self.similar.to_dict()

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
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if episode_run_time is not UNSET:
            field_dict["episode_run_time"] = episode_run_time
        if genres is not UNSET:
            field_dict["genres"] = genres
        if homepage is not UNSET:
            field_dict["homepage"] = homepage
        if in_production is not UNSET:
            field_dict["in_production"] = in_production
        if languages is not UNSET:
            field_dict["languages"] = languages
        if last_air_date is not UNSET:
            field_dict["last_air_date"] = last_air_date
        if last_episode_to_air is not UNSET:
            field_dict["last_episode_to_air"] = last_episode_to_air
        if next_episode_to_air is not UNSET:
            field_dict["next_episode_to_air"] = next_episode_to_air
        if networks is not UNSET:
            field_dict["networks"] = networks
        if number_of_episodes is not UNSET:
            field_dict["number_of_episodes"] = number_of_episodes
        if number_of_seasons is not UNSET:
            field_dict["number_of_seasons"] = number_of_seasons
        if production_companies is not UNSET:
            field_dict["production_companies"] = production_companies
        if production_countries is not UNSET:
            field_dict["production_countries"] = production_countries
        if seasons is not UNSET:
            field_dict["seasons"] = seasons
        if spoken_languages is not UNSET:
            field_dict["spoken_languages"] = spoken_languages
        if status is not UNSET:
            field_dict["status"] = status
        if tagline is not UNSET:
            field_dict["tagline"] = tagline
        if type_ is not UNSET:
            field_dict["type"] = type_
        if recommendations is not UNSET:
            field_dict["recommendations"] = recommendations
        if similar is not UNSET:
            field_dict["similar"] = similar

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator import Creator
        from ..models.language import Language
        from ..models.multi_list_page import MultiListPage
        from ..models.object_ import Object
        from ..models.organization_base import OrganizationBase
        from ..models.production_country import ProductionCountry
        from ..models.tv_list_page import TvListPage
        from ..models.tv_series_episode import TvSeriesEpisode
        from ..models.tv_series_season import TvSeriesSeason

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

        _created_by = d.pop("created_by", UNSET)
        created_by: list[Creator] | Unset = UNSET
        if _created_by is not UNSET:
            created_by = []
            for created_by_item_data in _created_by:
                created_by_item = Creator.from_dict(created_by_item_data)

                created_by.append(created_by_item)

        episode_run_time = d.pop("episode_run_time", UNSET)

        _genres = d.pop("genres", UNSET)
        genres: list[Object] | Unset = UNSET
        if _genres is not UNSET:
            genres = []
            for genres_item_data in _genres:
                genres_item = Object.from_dict(genres_item_data)

                genres.append(genres_item)

        homepage = d.pop("homepage", UNSET)

        in_production = d.pop("in_production", UNSET)

        languages = cast(list[str], d.pop("languages", UNSET))

        _last_air_date = d.pop("last_air_date", UNSET)
        last_air_date: datetime.date | Unset
        if isinstance(_last_air_date, Unset):
            last_air_date = UNSET
        else:
            last_air_date = isoparse(_last_air_date).date()

        _last_episode_to_air = d.pop("last_episode_to_air", UNSET)
        last_episode_to_air: TvSeriesEpisode | Unset
        if isinstance(_last_episode_to_air, Unset):
            last_episode_to_air = UNSET
        else:
            last_episode_to_air = TvSeriesEpisode.from_dict(_last_episode_to_air)

        _next_episode_to_air = d.pop("next_episode_to_air", UNSET)
        next_episode_to_air: TvSeriesEpisode | Unset
        if isinstance(_next_episode_to_air, Unset):
            next_episode_to_air = UNSET
        else:
            next_episode_to_air = TvSeriesEpisode.from_dict(_next_episode_to_air)

        _networks = d.pop("networks", UNSET)
        networks: list[OrganizationBase] | Unset = UNSET
        if _networks is not UNSET:
            networks = []
            for networks_item_data in _networks:
                networks_item = OrganizationBase.from_dict(networks_item_data)

                networks.append(networks_item)

        number_of_episodes = d.pop("number_of_episodes", UNSET)

        number_of_seasons = d.pop("number_of_seasons", UNSET)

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

        _seasons = d.pop("seasons", UNSET)
        seasons: list[TvSeriesSeason] | Unset = UNSET
        if _seasons is not UNSET:
            seasons = []
            for seasons_item_data in _seasons:
                seasons_item = TvSeriesSeason.from_dict(seasons_item_data)

                seasons.append(seasons_item)

        _spoken_languages = d.pop("spoken_languages", UNSET)
        spoken_languages: list[Language] | Unset = UNSET
        if _spoken_languages is not UNSET:
            spoken_languages = []
            for spoken_languages_item_data in _spoken_languages:
                spoken_languages_item = Language.from_dict(spoken_languages_item_data)

                spoken_languages.append(spoken_languages_item)

        status = d.pop("status", UNSET)

        tagline = d.pop("tagline", UNSET)

        type_ = d.pop("type", UNSET)

        _recommendations = d.pop("recommendations", UNSET)
        recommendations: MultiListPage | Unset
        if isinstance(_recommendations, Unset):
            recommendations = UNSET
        else:
            recommendations = MultiListPage.from_dict(_recommendations)

        _similar = d.pop("similar", UNSET)
        similar: TvListPage | Unset
        if isinstance(_similar, Unset):
            similar = UNSET
        else:
            similar = TvListPage.from_dict(_similar)

        tv_series = cls(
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
            created_by=created_by,
            episode_run_time=episode_run_time,
            genres=genres,
            homepage=homepage,
            in_production=in_production,
            languages=languages,
            last_air_date=last_air_date,
            last_episode_to_air=last_episode_to_air,
            next_episode_to_air=next_episode_to_air,
            networks=networks,
            number_of_episodes=number_of_episodes,
            number_of_seasons=number_of_seasons,
            production_companies=production_companies,
            production_countries=production_countries,
            seasons=seasons,
            spoken_languages=spoken_languages,
            status=status,
            tagline=tagline,
            type_=type_,
            recommendations=recommendations,
            similar=similar,
        )

        return tv_series
