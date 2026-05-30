from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationLogo")


@_attrs_define
class OrganizationLogo:
    """
    Attributes:
        aspect_ratio (float | Unset):
        file_path (str | Unset):
        height (int | Unset):
        id (str | Unset):
        file_type (str | Unset):
        vote_average (float | Unset):
        vote_count (int | Unset):
        width (int | Unset):
    """

    aspect_ratio: float | Unset = UNSET
    file_path: str | Unset = UNSET
    height: int | Unset = UNSET
    id: str | Unset = UNSET
    file_type: str | Unset = UNSET
    vote_average: float | Unset = UNSET
    vote_count: int | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        aspect_ratio = self.aspect_ratio

        file_path = self.file_path

        height = self.height

        id = self.id

        file_type = self.file_type

        vote_average = self.vote_average

        vote_count = self.vote_count

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if aspect_ratio is not UNSET:
            field_dict["aspect_ratio"] = aspect_ratio
        if file_path is not UNSET:
            field_dict["file_path"] = file_path
        if height is not UNSET:
            field_dict["height"] = height
        if id is not UNSET:
            field_dict["id"] = id
        if file_type is not UNSET:
            field_dict["file_type"] = file_type
        if vote_average is not UNSET:
            field_dict["vote_average"] = vote_average
        if vote_count is not UNSET:
            field_dict["vote_count"] = vote_count
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aspect_ratio = d.pop("aspect_ratio", UNSET)

        file_path = d.pop("file_path", UNSET)

        height = d.pop("height", UNSET)

        id = d.pop("id", UNSET)

        file_type = d.pop("file_type", UNSET)

        vote_average = d.pop("vote_average", UNSET)

        vote_count = d.pop("vote_count", UNSET)

        width = d.pop("width", UNSET)

        organization_logo = cls(
            aspect_ratio=aspect_ratio,
            file_path=file_path,
            height=height,
            id=id,
            file_type=file_type,
            vote_average=vote_average,
            vote_count=vote_count,
            width=width,
        )

        return organization_logo
