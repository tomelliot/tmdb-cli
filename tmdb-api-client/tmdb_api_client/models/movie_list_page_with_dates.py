from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.movie_list_item import MovieListItem
    from ..models.movie_list_page_with_dates_dates import MovieListPageWithDatesDates


T = TypeVar("T", bound="MovieListPageWithDates")


@_attrs_define
class MovieListPageWithDates:
    """
    Attributes:
        page (int):
        total_pages (int):
        total_results (int):
        results (list[MovieListItem]):
        dates (MovieListPageWithDatesDates):
    """

    page: int
    total_pages: int
    total_results: int
    results: list[MovieListItem]
    dates: MovieListPageWithDatesDates
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        total_pages = self.total_pages

        total_results = self.total_results

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        dates = self.dates.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "page": page,
                "total_pages": total_pages,
                "total_results": total_results,
                "results": results,
                "dates": dates,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.movie_list_item import MovieListItem
        from ..models.movie_list_page_with_dates_dates import MovieListPageWithDatesDates

        d = dict(src_dict)
        page = d.pop("page")

        total_pages = d.pop("total_pages")

        total_results = d.pop("total_results")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = MovieListItem.from_dict(results_item_data)

            results.append(results_item)

        dates = MovieListPageWithDatesDates.from_dict(d.pop("dates"))

        movie_list_page_with_dates = cls(
            page=page,
            total_pages=total_pages,
            total_results=total_results,
            results=results,
            dates=dates,
        )

        movie_list_page_with_dates.additional_properties = d
        return movie_list_page_with_dates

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
