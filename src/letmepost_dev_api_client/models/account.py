from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_instagram import AccountInstagram
    from ..models.account_pinterest import AccountPinterest


T = TypeVar("T", bound="Account")


@_attrs_define
class Account:
    """A connected platform account. Secrets never leak — only display name, platform identifiers, and lifecycle
    timestamps. Platform-specific extension blocks (e.g. `pinterest`, `instagram`) carry non-sensitive metadata.

        Attributes:
            id (UUID):
            profile_id (UUID):
            platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect requests return
                `platform_not_enabled` until approval lands.
            platform_account_id (str): The platform's own user/account id (e.g. Twitter user id, IG Business id).
            display_name (None | str):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            token_expires_at (datetime.datetime | None | Unset):
            pinterest (AccountPinterest | Unset): Pinterest-only metadata block.
            instagram (AccountInstagram | Unset): Instagram-only metadata block. `accountType` and `grantedScopes` echo what
                Meta reports.
    """

    id: UUID
    profile_id: UUID
    platform: Platform
    platform_account_id: str
    display_name: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    token_expires_at: datetime.datetime | None | Unset = UNSET
    pinterest: AccountPinterest | Unset = UNSET
    instagram: AccountInstagram | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        profile_id = str(self.profile_id)

        platform = self.platform.value

        platform_account_id = self.platform_account_id

        display_name: None | str
        display_name = self.display_name

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        token_expires_at: None | str | Unset
        if isinstance(self.token_expires_at, Unset):
            token_expires_at = UNSET
        elif isinstance(self.token_expires_at, datetime.datetime):
            token_expires_at = self.token_expires_at.isoformat()
        else:
            token_expires_at = self.token_expires_at

        pinterest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pinterest, Unset):
            pinterest = self.pinterest.to_dict()

        instagram: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instagram, Unset):
            instagram = self.instagram.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "profileId": profile_id,
                "platform": platform,
                "platformAccountId": platform_account_id,
                "displayName": display_name,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )
        if token_expires_at is not UNSET:
            field_dict["tokenExpiresAt"] = token_expires_at
        if pinterest is not UNSET:
            field_dict["pinterest"] = pinterest
        if instagram is not UNSET:
            field_dict["instagram"] = instagram

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_instagram import AccountInstagram
        from ..models.account_pinterest import AccountPinterest

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        profile_id = UUID(d.pop("profileId"))

        platform = Platform(d.pop("platform"))

        platform_account_id = d.pop("platformAccountId")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("displayName"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_token_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return token_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        token_expires_at = _parse_token_expires_at(d.pop("tokenExpiresAt", UNSET))

        _pinterest = d.pop("pinterest", UNSET)
        pinterest: AccountPinterest | Unset
        if isinstance(_pinterest, Unset):
            pinterest = UNSET
        else:
            pinterest = AccountPinterest.from_dict(_pinterest)

        _instagram = d.pop("instagram", UNSET)
        instagram: AccountInstagram | Unset
        if isinstance(_instagram, Unset):
            instagram = UNSET
        else:
            instagram = AccountInstagram.from_dict(_instagram)

        account = cls(
            id=id,
            profile_id=profile_id,
            platform=platform,
            platform_account_id=platform_account_id,
            display_name=display_name,
            created_at=created_at,
            updated_at=updated_at,
            token_expires_at=token_expires_at,
            pinterest=pinterest,
            instagram=instagram,
        )

        account.additional_properties = d
        return account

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
