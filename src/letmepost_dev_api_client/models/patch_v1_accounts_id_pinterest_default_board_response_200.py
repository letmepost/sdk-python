from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchV1AccountsIdPinterestDefaultBoardResponse200")


@_attrs_define
class PatchV1AccountsIdPinterestDefaultBoardResponse200:
    """
    Attributes:
        id (str):
        default_board_id (None | str | Unset):
        default_board_name (None | str | Unset):
    """

    id: str
    default_board_id: None | str | Unset = UNSET
    default_board_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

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
        field_dict.update(
            {
                "id": id,
            }
        )
        if default_board_id is not UNSET:
            field_dict["defaultBoardId"] = default_board_id
        if default_board_name is not UNSET:
            field_dict["defaultBoardName"] = default_board_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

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

        patch_v1_accounts_id_pinterest_default_board_response_200 = cls(
            id=id,
            default_board_id=default_board_id,
            default_board_name=default_board_name,
        )

        patch_v1_accounts_id_pinterest_default_board_response_200.additional_properties = d
        return patch_v1_accounts_id_pinterest_default_board_response_200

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
