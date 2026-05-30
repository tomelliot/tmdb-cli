from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.media_media_type import MediaMediaType

T = TypeVar("T", bound="Media")


@_attrs_define
class Media:
    """
    Attributes:
        media_type (MediaMediaType):
    """

    media_type: MediaMediaType

    def to_dict(self) -> dict[str, Any]:
        media_type = self.media_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "media_type": media_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        media_type = MediaMediaType(d.pop("media_type"))

        media = cls(
            media_type=media_type,
        )

        return media
