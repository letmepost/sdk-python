from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..models.post_status import PostStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_account import PostAccount
    from ..models.post_attempt import PostAttempt


T = TypeVar("T", bound="PostDetail")


@_attrs_define
class PostDetail:
    """
    Attributes:
        id (str):
        profile_id (str):
        account_id (str):
        account (PostAccount):
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect requests return
            `platform_not_enabled` until approval lands.
        status (PostStatus): Lifecycle state of a single per-target post row. `canceled` is the terminal state reached
            via `DELETE /v1/posts/{id}` on a queued scheduled post.
        text (str):
        media_refs (list[Any]):
        scheduled_at (datetime.datetime | None):
        published_at (datetime.datetime | None):
        platform_uri (None | str):
        platform_cid (None | str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        attempts (list[PostAttempt]):
        error (Any | Unset):
    """

    id: str
    profile_id: str
    account_id: str
    account: PostAccount
    platform: Platform
    status: PostStatus
    text: str
    media_refs: list[Any]
    scheduled_at: datetime.datetime | None
    published_at: datetime.datetime | None
    platform_uri: None | str
    platform_cid: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    attempts: list[PostAttempt]
    error: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        profile_id = self.profile_id

        account_id = self.account_id

        account = self.account.to_dict()

        platform = self.platform.value

        status = self.status.value

        text = self.text

        media_refs = self.media_refs

        scheduled_at: None | str
        if isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at

        published_at: None | str
        if isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        platform_uri: None | str
        platform_uri = self.platform_uri

        platform_cid: None | str
        platform_cid = self.platform_cid

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        attempts = []
        for attempts_item_data in self.attempts:
            attempts_item = attempts_item_data.to_dict()
            attempts.append(attempts_item)

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "profileId": profile_id,
                "accountId": account_id,
                "account": account,
                "platform": platform,
                "status": status,
                "text": text,
                "mediaRefs": media_refs,
                "scheduledAt": scheduled_at,
                "publishedAt": published_at,
                "platformUri": platform_uri,
                "platformCid": platform_cid,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "attempts": attempts,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_account import PostAccount
        from ..models.post_attempt import PostAttempt

        d = dict(src_dict)
        id = d.pop("id")

        profile_id = d.pop("profileId")

        account_id = d.pop("accountId")

        account = PostAccount.from_dict(d.pop("account"))

        platform = Platform(d.pop("platform"))

        status = PostStatus(d.pop("status"))

        text = d.pop("text")

        media_refs = cast(list[Any], d.pop("mediaRefs"))

        def _parse_scheduled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_at_type_0 = datetime.datetime.fromisoformat(data)

                return scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt"))

        def _parse_published_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)

                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        published_at = _parse_published_at(d.pop("publishedAt"))

        def _parse_platform_uri(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_uri = _parse_platform_uri(d.pop("platformUri"))

        def _parse_platform_cid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_cid = _parse_platform_cid(d.pop("platformCid"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        attempts = []
        _attempts = d.pop("attempts")
        for attempts_item_data in _attempts:
            attempts_item = PostAttempt.from_dict(attempts_item_data)

            attempts.append(attempts_item)

        error = d.pop("error", UNSET)

        post_detail = cls(
            id=id,
            profile_id=profile_id,
            account_id=account_id,
            account=account,
            platform=platform,
            status=status,
            text=text,
            media_refs=media_refs,
            scheduled_at=scheduled_at,
            published_at=published_at,
            platform_uri=platform_uri,
            platform_cid=platform_cid,
            created_at=created_at,
            updated_at=updated_at,
            attempts=attempts,
            error=error,
        )

        post_detail.additional_properties = d
        return post_detail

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
