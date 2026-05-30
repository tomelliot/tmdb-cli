from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConfigurationDetailsResponse200Images")


@_attrs_define
class ConfigurationDetailsResponse200Images:
    """
    Attributes:
        base_url (str):  Example: http://image.tmdb.org/t/p/.
        secure_base_url (str):  Example: https://image.tmdb.org/t/p/.
        backdrop_sizes (list[str]):
        logo_sizes (list[str]):
        poster_sizes (list[str]):
        profile_sizes (list[str]):
        still_sizes (list[str]):
    """

    base_url: str
    secure_base_url: str
    backdrop_sizes: list[str]
    logo_sizes: list[str]
    poster_sizes: list[str]
    profile_sizes: list[str]
    still_sizes: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_url = self.base_url

        secure_base_url = self.secure_base_url

        backdrop_sizes = self.backdrop_sizes

        logo_sizes = self.logo_sizes

        poster_sizes = self.poster_sizes

        profile_sizes = self.profile_sizes

        still_sizes = self.still_sizes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "base_url": base_url,
                "secure_base_url": secure_base_url,
                "backdrop_sizes": backdrop_sizes,
                "logo_sizes": logo_sizes,
                "poster_sizes": poster_sizes,
                "profile_sizes": profile_sizes,
                "still_sizes": still_sizes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        base_url = d.pop("base_url")

        secure_base_url = d.pop("secure_base_url")

        backdrop_sizes = cast(list[str], d.pop("backdrop_sizes"))

        logo_sizes = cast(list[str], d.pop("logo_sizes"))

        poster_sizes = cast(list[str], d.pop("poster_sizes"))

        profile_sizes = cast(list[str], d.pop("profile_sizes"))

        still_sizes = cast(list[str], d.pop("still_sizes"))

        configuration_details_response_200_images = cls(
            base_url=base_url,
            secure_base_url=secure_base_url,
            backdrop_sizes=backdrop_sizes,
            logo_sizes=logo_sizes,
            poster_sizes=poster_sizes,
            profile_sizes=profile_sizes,
            still_sizes=still_sizes,
        )

        configuration_details_response_200_images.additional_properties = d
        return configuration_details_response_200_images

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
