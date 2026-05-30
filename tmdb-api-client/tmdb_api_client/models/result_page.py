from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ResultPage")


@_attrs_define
class ResultPage:
    """
    Attributes:
        page (int):
        total_pages (int):
        total_results (int):
    """

    page: int
    total_pages: int
    total_results: int

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        total_pages = self.total_pages

        total_results = self.total_results

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "page": page,
                "total_pages": total_pages,
                "total_results": total_results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        page = d.pop("page")

        total_pages = d.pop("total_pages")

        total_results = d.pop("total_results")

        result_page = cls(
            page=page,
            total_pages=total_pages,
            total_results=total_results,
        )

        return result_page
