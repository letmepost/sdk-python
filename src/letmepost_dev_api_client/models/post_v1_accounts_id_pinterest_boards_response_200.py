from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pinterest_board_privacy_type_1 import PinterestBoardPrivacyType1
from ..models.pinterest_board_privacy_type_2_type_1 import PinterestBoardPrivacyType2Type1
from ..models.pinterest_board_privacy_type_3_type_1 import PinterestBoardPrivacyType3Type1
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1AccountsIdPinterestBoardsResponse200")


@_attrs_define
class PostV1AccountsIdPinterestBoardsResponse200:
    """
    Attributes:
        id (str):
        name (str):
        privacy (None | PinterestBoardPrivacyType1 | PinterestBoardPrivacyType2Type1 | PinterestBoardPrivacyType3Type1 |
            Unset):
        existing (bool | Unset):
        default_board_id (str | Unset):
        default_board_name (str | Unset):
    """

    id: str
    name: str
    privacy: (
        None | PinterestBoardPrivacyType1 | PinterestBoardPrivacyType2Type1 | PinterestBoardPrivacyType3Type1 | Unset
    ) = UNSET
    existing: bool | Unset = UNSET
    default_board_id: str | Unset = UNSET
    default_board_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        privacy: None | str | Unset
        if isinstance(self.privacy, Unset):
            privacy = UNSET
        elif isinstance(self.privacy, PinterestBoardPrivacyType1):
            privacy = self.privacy.value
        elif isinstance(self.privacy, PinterestBoardPrivacyType2Type1):
            privacy = self.privacy.value
        elif isinstance(self.privacy, PinterestBoardPrivacyType3Type1):
            privacy = self.privacy.value
        else:
            privacy = self.privacy

        existing = self.existing

        default_board_id = self.default_board_id

        default_board_name = self.default_board_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if privacy is not UNSET:
            field_dict["privacy"] = privacy
        if existing is not UNSET:
            field_dict["existing"] = existing
        if default_board_id is not UNSET:
            field_dict["defaultBoardId"] = default_board_id
        if default_board_name is not UNSET:
            field_dict["defaultBoardName"] = default_board_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_privacy(
            data: object,
        ) -> (
            None
            | PinterestBoardPrivacyType1
            | PinterestBoardPrivacyType2Type1
            | PinterestBoardPrivacyType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                privacy_type_1 = PinterestBoardPrivacyType1(data)

                return privacy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                privacy_type_2_type_1 = PinterestBoardPrivacyType2Type1(data)

                return privacy_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                privacy_type_3_type_1 = PinterestBoardPrivacyType3Type1(data)

                return privacy_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PinterestBoardPrivacyType1
                | PinterestBoardPrivacyType2Type1
                | PinterestBoardPrivacyType3Type1
                | Unset,
                data,
            )

        privacy = _parse_privacy(d.pop("privacy", UNSET))

        existing = d.pop("existing", UNSET)

        default_board_id = d.pop("defaultBoardId", UNSET)

        default_board_name = d.pop("defaultBoardName", UNSET)

        post_v1_accounts_id_pinterest_boards_response_200 = cls(
            id=id,
            name=name,
            privacy=privacy,
            existing=existing,
            default_board_id=default_board_id,
            default_board_name=default_board_name,
        )

        post_v1_accounts_id_pinterest_boards_response_200.additional_properties = d
        return post_v1_accounts_id_pinterest_boards_response_200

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
