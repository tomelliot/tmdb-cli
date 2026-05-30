from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Organization")


@_attrs_define
class Organization:
    """
    Attributes:
        id (int): The identifier property represents any kind of identifier for any kind of
            [Thing](https://schema.org/Thing), such as ISBNs, GTIN codes, UUIDs etc.
        name (str):
        origin_country (str | Unset): [ISO 3166-1 alpha-2 code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)
        logo_path (str | Unset):
        headquarters (str | Unset):
        homepage (str | Unset):
    """

    id: int
    name: str
    origin_country: str | Unset = UNSET
    logo_path: str | Unset = UNSET
    headquarters: str | Unset = UNSET
    homepage: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        origin_country = self.origin_country

        logo_path = self.logo_path

        headquarters = self.headquarters

        homepage = self.homepage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if origin_country is not UNSET:
            field_dict["origin_country"] = origin_country
        if logo_path is not UNSET:
            field_dict["logo_path"] = logo_path
        if headquarters is not UNSET:
            field_dict["headquarters"] = headquarters
        if homepage is not UNSET:
            field_dict["homepage"] = homepage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        origin_country = d.pop("origin_country", UNSET)

        logo_path = d.pop("logo_path", UNSET)

        headquarters = d.pop("headquarters", UNSET)

        homepage = d.pop("homepage", UNSET)

        organization = cls(
            id=id,
            name=name,
            origin_country=origin_country,
            logo_path=logo_path,
            headquarters=headquarters,
            homepage=homepage,
        )

        organization.additional_properties = d
        return organization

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
