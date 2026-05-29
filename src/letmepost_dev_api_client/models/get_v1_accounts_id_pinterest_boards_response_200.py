from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pinterest_board import PinterestBoard


T = TypeVar("T", bound="GetV1AccountsIdPinterestBoardsResponse200")


@_attrs_define
class GetV1AccountsIdPinterestBoardsResponse200:
    """
    Attributes:
        data (list[PinterestBoard]):
        default_board_id (None | str | Unset):
    """

    data: list[PinterestBoard]
    default_board_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        default_board_id: None | str | Unset
        if isinstance(self.default_board_id, Unset):
            default_board_id = UNSET
        else:
            default_board_id = self.default_board_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
            }
        )
        if default_board_id is not UNSET:
            field_dict["defaultBoardId"] = default_board_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pinterest_board import PinterestBoard

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = PinterestBoard.from_dict(data_item_data)

            data.append(data_item)

        def _parse_default_board_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_board_id = _parse_default_board_id(d.pop("defaultBoardId", UNSET))

        get_v1_accounts_id_pinterest_boards_response_200 = cls(
            data=data,
            default_board_id=default_board_id,
        )

        get_v1_accounts_id_pinterest_boards_response_200.additional_properties = d
        return get_v1_accounts_id_pinterest_boards_response_200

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
