from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CrewListItem")


@_attrs_define
class CrewListItem:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        credit_id (str | Unset):
        original_name (str | Unset):
        gender (int | Unset):
        profile_path (str | Unset):
        adult (bool | Unset):
        known_for_department (str | Unset):
        popularity (float | Unset):
        department (str | Unset):
        job (str | Unset):
    """

    id: int
    name: str
    credit_id: str | Unset = UNSET
    original_name: str | Unset = UNSET
    gender: int | Unset = UNSET
    profile_path: str | Unset = UNSET
    adult: bool | Unset = UNSET
    known_for_department: str | Unset = UNSET
    popularity: float | Unset = UNSET
    department: str | Unset = UNSET
    job: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        credit_id = self.credit_id

        original_name = self.original_name

        gender = self.gender

        profile_path = self.profile_path

        adult = self.adult

        known_for_department = self.known_for_department

        popularity = self.popularity

        department = self.department

        job = self.job

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if credit_id is not UNSET:
            field_dict["credit_id"] = credit_id
        if original_name is not UNSET:
            field_dict["original_name"] = original_name
        if gender is not UNSET:
            field_dict["gender"] = gender
        if profile_path is not UNSET:
            field_dict["profile_path"] = profile_path
        if adult is not UNSET:
            field_dict["adult"] = adult
        if known_for_department is not UNSET:
            field_dict["known_for_department"] = known_for_department
        if popularity is not UNSET:
            field_dict["popularity"] = popularity
        if department is not UNSET:
            field_dict["department"] = department
        if job is not UNSET:
            field_dict["job"] = job

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        credit_id = d.pop("credit_id", UNSET)

        original_name = d.pop("original_name", UNSET)

        gender = d.pop("gender", UNSET)

        profile_path = d.pop("profile_path", UNSET)

        adult = d.pop("adult", UNSET)

        known_for_department = d.pop("known_for_department", UNSET)

        popularity = d.pop("popularity", UNSET)

        department = d.pop("department", UNSET)

        job = d.pop("job", UNSET)

        crew_list_item = cls(
            id=id,
            name=name,
            credit_id=credit_id,
            original_name=original_name,
            gender=gender,
            profile_path=profile_path,
            adult=adult,
            known_for_department=known_for_department,
            popularity=popularity,
            department=department,
            job=job,
        )

        return crew_list_item
