from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_logo import OrganizationLogo


T = TypeVar("T", bound="NetworkImagesResponse200")


@_attrs_define
class NetworkImagesResponse200:
    """
    Attributes:
        id (int | Unset):
        logos (list[OrganizationLogo] | Unset):
    """

    id: int | Unset = UNSET
    logos: list[OrganizationLogo] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        logos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.logos, Unset):
            logos = []
            for logos_item_data in self.logos:
                logos_item = logos_item_data.to_dict()
                logos.append(logos_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if logos is not UNSET:
            field_dict["logos"] = logos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.organization_logo import OrganizationLogo

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _logos = d.pop("logos", UNSET)
        logos: list[OrganizationLogo] | Unset = UNSET
        if _logos is not UNSET:
            logos = []
            for logos_item_data in _logos:
                logos_item = OrganizationLogo.from_dict(logos_item_data)

                logos.append(logos_item)

        network_images_response_200 = cls(
            id=id,
            logos=logos,
        )

        network_images_response_200.additional_properties = d
        return network_images_response_200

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
