from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.target_options_type_1_platform import TargetOptionsType1Platform
from ..types import UNSET, Unset

T = TypeVar("T", bound="TargetOptionsType1")


@_attrs_define
class TargetOptionsType1:
    """
    Attributes:
        platform (TargetOptionsType1Platform):
        board_id (str | Unset): Pinterest board to pin to. Falls back to the account's default board when omitted.
        destination_url (str | Unset): Outbound link attached to the pin.
        title (str | Unset):
        cover_image_url (str | Unset): Cover image URL for video pins.
    """

    platform: TargetOptionsType1Platform
    board_id: str | Unset = UNSET
    destination_url: str | Unset = UNSET
    title: str | Unset = UNSET
    cover_image_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        board_id = self.board_id

        destination_url = self.destination_url

        title = self.title

        cover_image_url = self.cover_image_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
            }
        )
        if board_id is not UNSET:
            field_dict["boardId"] = board_id
        if destination_url is not UNSET:
            field_dict["destinationUrl"] = destination_url
        if title is not UNSET:
            field_dict["title"] = title
        if cover_image_url is not UNSET:
            field_dict["coverImageUrl"] = cover_image_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        platform = TargetOptionsType1Platform(d.pop("platform"))

        board_id = d.pop("boardId", UNSET)

        destination_url = d.pop("destinationUrl", UNSET)

        title = d.pop("title", UNSET)

        cover_image_url = d.pop("coverImageUrl", UNSET)

        target_options_type_1 = cls(
            platform=platform,
            board_id=board_id,
            destination_url=destination_url,
            title=title,
            cover_image_url=cover_image_url,
        )

        target_options_type_1.additional_properties = d
        return target_options_type_1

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
