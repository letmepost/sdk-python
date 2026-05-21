from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.post_v1_accounts_id_pinterest_boards_body_privacy import PostV1AccountsIdPinterestBoardsBodyPrivacy
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1AccountsIdPinterestBoardsBody")


@_attrs_define
class PostV1AccountsIdPinterestBoardsBody:
    """
    Attributes:
        name (str):
        description (str | Unset):
        privacy (PostV1AccountsIdPinterestBoardsBodyPrivacy | Unset):
        set_as_default (bool | Unset): Lift the new board id into `tokenMetadata.defaultBoardId`.
        upsert (bool | Unset): When true, a duplicate-name response from Pinterest resolves to a 200 with the existing
            board (`existing: true`) instead of a `platform_rejected` failure.
    """

    name: str
    description: str | Unset = UNSET
    privacy: PostV1AccountsIdPinterestBoardsBodyPrivacy | Unset = UNSET
    set_as_default: bool | Unset = UNSET
    upsert: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        privacy: str | Unset = UNSET
        if not isinstance(self.privacy, Unset):
            privacy = self.privacy.value

        set_as_default = self.set_as_default

        upsert = self.upsert

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if privacy is not UNSET:
            field_dict["privacy"] = privacy
        if set_as_default is not UNSET:
            field_dict["setAsDefault"] = set_as_default
        if upsert is not UNSET:
            field_dict["upsert"] = upsert

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        _privacy = d.pop("privacy", UNSET)
        privacy: PostV1AccountsIdPinterestBoardsBodyPrivacy | Unset
        if isinstance(_privacy, Unset):
            privacy = UNSET
        else:
            privacy = PostV1AccountsIdPinterestBoardsBodyPrivacy(_privacy)

        set_as_default = d.pop("setAsDefault", UNSET)

        upsert = d.pop("upsert", UNSET)

        post_v1_accounts_id_pinterest_boards_body = cls(
            name=name,
            description=description,
            privacy=privacy,
            set_as_default=set_as_default,
            upsert=upsert,
        )

        post_v1_accounts_id_pinterest_boards_body.additional_properties = d
        return post_v1_accounts_id_pinterest_boards_body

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
