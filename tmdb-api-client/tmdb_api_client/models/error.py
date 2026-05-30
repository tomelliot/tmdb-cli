from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Error")


@_attrs_define
class Error:
    """
    Attributes:
        success (bool):
        status_code (int):
        status_message (str):
    """

    success: bool
    status_code: int
    status_message: str

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        status_code = self.status_code

        status_message = self.status_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "success": success,
                "status_code": status_code,
                "status_message": status_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success")

        status_code = d.pop("status_code")

        status_message = d.pop("status_message")

        error = cls(
            success=success,
            status_code=status_code,
            status_message=status_message,
        )

        return error
