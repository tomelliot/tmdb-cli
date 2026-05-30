from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.collection_list_item import CollectionListItem


T = TypeVar("T", bound="CollectionListPage")


@_attrs_define
class CollectionListPage:
    """
    Attributes:
        page (int):
        total_pages (int):
        total_results (int):
        results (list[CollectionListItem]):
    """

    page: int
    total_pages: int
    total_results: int
    results: list[CollectionListItem]

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        total_pages = self.total_pages

        total_results = self.total_results

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}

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
        from ..models.collection_list_item import CollectionListItem

        d = dict(src_dict)
        page = d.pop("page")

        total_pages = d.pop("total_pages")

        total_results = d.pop("total_results")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = CollectionListItem.from_dict(results_item_data)

            results.append(results_item)

        collection_list_page = cls(
            page=page,
            total_pages=total_pages,
            total_results=total_results,
            results=results,
        )

        return collection_list_page
