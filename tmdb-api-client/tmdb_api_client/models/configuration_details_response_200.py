from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.configuration_details_response_200_images import ConfigurationDetailsResponse200Images


T = TypeVar("T", bound="ConfigurationDetailsResponse200")


@_attrs_define
class ConfigurationDetailsResponse200:
    """
    Attributes:
        images (ConfigurationDetailsResponse200Images):
        change_keys (list[str]):
    """

    images: ConfigurationDetailsResponse200Images
    change_keys: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        images = self.images.to_dict()

        change_keys = self.change_keys

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "images": images,
                "change_keys": change_keys,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_details_response_200_images import ConfigurationDetailsResponse200Images

        d = dict(src_dict)
        images = ConfigurationDetailsResponse200Images.from_dict(d.pop("images"))

        change_keys = cast(list[str], d.pop("change_keys"))

        configuration_details_response_200 = cls(
            images=images,
            change_keys=change_keys,
        )

        configuration_details_response_200.additional_properties = d
        return configuration_details_response_200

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
