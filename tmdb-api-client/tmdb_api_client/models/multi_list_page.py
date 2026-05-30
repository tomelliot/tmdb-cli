from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType
    from ..models.person_list_item_with_media_type import PersonListItemWithMediaType
    from ..models.tv_list_item_with_media_type import TvListItemWithMediaType


T = TypeVar("T", bound="MultiListPage")


@_attrs_define
class MultiListPage:
    """
    Attributes:
        page (int):
        total_pages (int):
        total_results (int):
        results (list[MovieListItemWithMediaType | PersonListItemWithMediaType | TvListItemWithMediaType]):
    """

    page: int
    total_pages: int
    total_results: int
    results: list[MovieListItemWithMediaType | PersonListItemWithMediaType | TvListItemWithMediaType]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType
        from ..models.person_list_item_with_media_type import PersonListItemWithMediaType

        page = self.page

        total_pages = self.total_pages

        total_results = self.total_results

        results = []
        for results_item_data in self.results:
            results_item: dict[str, Any]
            if isinstance(results_item_data, MovieListItemWithMediaType):
                results_item = results_item_data.to_dict()
            elif isinstance(results_item_data, PersonListItemWithMediaType):
                results_item = results_item_data.to_dict()
            else:
                results_item = results_item_data.to_dict()

            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "page": page,
                "total_pages": total_pages,
                "total_results": total_results,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType
        from ..models.person_list_item_with_media_type import PersonListItemWithMediaType
        from ..models.tv_list_item_with_media_type import TvListItemWithMediaType

        d = dict(src_dict)
        page = d.pop("page")

        total_pages = d.pop("total_pages")

        total_results = d.pop("total_results")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:

            def _parse_results_item(
                data: object,
            ) -> MovieListItemWithMediaType | PersonListItemWithMediaType | TvListItemWithMediaType:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    results_item_type_0 = MovieListItemWithMediaType.from_dict(data)

                    return results_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    results_item_type_1 = PersonListItemWithMediaType.from_dict(data)

                    return results_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                results_item_type_2 = TvListItemWithMediaType.from_dict(data)

                return results_item_type_2

            results_item = _parse_results_item(results_item_data)

            results.append(results_item)

        multi_list_page = cls(
            page=page,
            total_pages=total_pages,
            total_results=total_results,
            results=results,
        )

        multi_list_page.additional_properties = d
        return multi_list_page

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
