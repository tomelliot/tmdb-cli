from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Department")


@_attrs_define
class Department:
    """
    Attributes:
        department (str): The name of the department
        jobs (list[str]):
    """

    department: str
    jobs: list[str]

    def to_dict(self) -> dict[str, Any]:
        department = self.department

        jobs = self.jobs

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "department": department,
                "jobs": jobs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        department = d.pop("department")

        jobs = cast(list[str], d.pop("jobs"))

        department = cls(
            department=department,
            jobs=jobs,
        )

        return department
