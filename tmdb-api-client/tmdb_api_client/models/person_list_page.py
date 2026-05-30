from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.person_list_item import PersonListItem


T = TypeVar("T", bound="PersonListPage")


@_attrs_define
class PersonListPage:
    """
    Attributes:
        page (int):
        total_pages (int):
        total_results (int):
        results (list[PersonListItem]):
    """

    page: int
    total_pages: int
    total_results: int
    results: list[PersonListItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        total_pages = self.total_pages

        total_results = self.total_results

        results = []
        for results_item_data in self.results:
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
        from ..models.person_list_item import PersonListItem

        d = dict(src_dict)
        page = d.pop("page")

        total_pages = d.pop("total_pages")

        total_results = d.pop("total_results")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = PersonListItem.from_dict(results_item_data)

            results.append(results_item)

        person_list_page = cls(
            page=page,
            total_pages=total_pages,
            total_results=total_results,
            results=results,
        )

        person_list_page.additional_properties = d
        return person_list_page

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
