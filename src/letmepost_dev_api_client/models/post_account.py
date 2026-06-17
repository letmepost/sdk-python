from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform

T = TypeVar("T", bound="PostAccount")


@_attrs_define
class PostAccount:
    """
    Attributes:
        id (str):
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect requests return
            `platform_not_enabled` until approval lands.
        platform_account_id (str):
        display_name (None | str):
    """

    id: str
    platform: Platform
    platform_account_id: str
    display_name: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        platform = self.platform.value

        platform_account_id = self.platform_account_id

        display_name: None | str
        display_name = self.display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "platform": platform,
                "platformAccountId": platform_account_id,
                "displayName": display_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        platform = Platform(d.pop("platform"))

        platform_account_id = d.pop("platformAccountId")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("displayName"))

        post_account = cls(
            id=id,
            platform=platform,
            platform_account_id=platform_account_id,
            display_name=display_name,
        )

        post_account.additional_properties = d
        return post_account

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
