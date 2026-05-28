from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountPinterest")


@_attrs_define
class AccountPinterest:
    """Pinterest-only metadata block.

    Attributes:
        default_board_id (None | str | Unset):
        default_board_name (None | str | Unset):
    """

    default_board_id: None | str | Unset = UNSET
    default_board_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_board_id: None | str | Unset
        if isinstance(self.default_board_id, Unset):
            default_board_id = UNSET
        else:
            default_board_id = self.default_board_id

        default_board_name: None | str | Unset
        if isinstance(self.default_board_name, Unset):
            default_board_name = UNSET
        else:
            default_board_name = self.default_board_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_board_id is not UNSET:
            field_dict["defaultBoardId"] = default_board_id
        if default_board_name is not UNSET:
            field_dict["defaultBoardName"] = default_board_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_default_board_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_board_id = _parse_default_board_id(d.pop("defaultBoardId", UNSET))

        def _parse_default_board_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_board_name = _parse_default_board_name(d.pop("defaultBoardName", UNSET))

        account_pinterest = cls(
            default_board_id=default_board_id,
            default_board_name=default_board_name,
        )

        account_pinterest.additional_properties = d
        return account_pinterest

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
