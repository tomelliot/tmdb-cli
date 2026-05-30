from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.media_media_type import MediaMediaType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType
    from ..models.tv_list_item_with_media_type import TvListItemWithMediaType


T = TypeVar("T", bound="PersonListItemWithMediaType")


@_attrs_define
class PersonListItemWithMediaType:
    """
    Attributes:
        media_type (MediaMediaType):
        id (int):
        name (str):
        original_name (str):
        adult (bool | Unset):
        gender (int | Unset):
        known_for_department (str | Unset):
        popularity (float | Unset):
        profile_path (str | Unset):
        known_for (list[MovieListItemWithMediaType | TvListItemWithMediaType] | Unset):
    """

    media_type: MediaMediaType
    id: int
    name: str
    original_name: str
    adult: bool | Unset = UNSET
    gender: int | Unset = UNSET
    known_for_department: str | Unset = UNSET
    popularity: float | Unset = UNSET
    profile_path: str | Unset = UNSET
    known_for: list[MovieListItemWithMediaType | TvListItemWithMediaType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType

        media_type = self.media_type.value

        id = self.id

        name = self.name

        original_name = self.original_name

        adult = self.adult

        gender = self.gender

        known_for_department = self.known_for_department

        popularity = self.popularity

        profile_path = self.profile_path

        known_for: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.known_for, Unset):
            known_for = []
            for known_for_item_data in self.known_for:
                known_for_item: dict[str, Any]
                if isinstance(known_for_item_data, MovieListItemWithMediaType):
                    known_for_item = known_for_item_data.to_dict()
                else:
                    known_for_item = known_for_item_data.to_dict()

                known_for.append(known_for_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "media_type": media_type,
                "id": id,
                "name": name,
                "original_name": original_name,
            }
        )
        if adult is not UNSET:
            field_dict["adult"] = adult
        if gender is not UNSET:
            field_dict["gender"] = gender
        if known_for_department is not UNSET:
            field_dict["known_for_department"] = known_for_department
        if popularity is not UNSET:
            field_dict["popularity"] = popularity
        if profile_path is not UNSET:
            field_dict["profile_path"] = profile_path
        if known_for is not UNSET:
            field_dict["known_for"] = known_for

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.movie_list_item_with_media_type import MovieListItemWithMediaType
        from ..models.tv_list_item_with_media_type import TvListItemWithMediaType

        d = dict(src_dict)
        media_type = MediaMediaType(d.pop("media_type"))

        id = d.pop("id")

        name = d.pop("name")

        original_name = d.pop("original_name")

        adult = d.pop("adult", UNSET)

        gender = d.pop("gender", UNSET)

        known_for_department = d.pop("known_for_department", UNSET)

        popularity = d.pop("popularity", UNSET)

        profile_path = d.pop("profile_path", UNSET)

        _known_for = d.pop("known_for", UNSET)
        known_for: list[MovieListItemWithMediaType | TvListItemWithMediaType] | Unset = UNSET
        if _known_for is not UNSET:
            known_for = []
            for known_for_item_data in _known_for:

                def _parse_known_for_item(data: object) -> MovieListItemWithMediaType | TvListItemWithMediaType:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        known_for_item_type_0 = MovieListItemWithMediaType.from_dict(data)

                        return known_for_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    known_for_item_type_1 = TvListItemWithMediaType.from_dict(data)

                    return known_for_item_type_1

                known_for_item = _parse_known_for_item(known_for_item_data)

                known_for.append(known_for_item)

        person_list_item_with_media_type = cls(
            media_type=media_type,
            id=id,
            name=name,
            original_name=original_name,
            adult=adult,
            gender=gender,
            known_for_department=known_for_department,
            popularity=popularity,
            profile_path=profile_path,
            known_for=known_for,
        )

        person_list_item_with_media_type.additional_properties = d
        return person_list_item_with_media_type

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
