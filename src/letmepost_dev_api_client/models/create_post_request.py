from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.first_comment import FirstComment
    from ..models.media_input import MediaInput
    from ..models.post_target import PostTarget


T = TypeVar("T", bound="CreatePostRequest")


@_attrs_define
class CreatePostRequest:
    """Multi-target publish request — fans a single body out to up to 25 connected accounts in one call. The legacy single-
    target `account: {}` shape is no longer accepted.

        Example:
            {'targets': [{'platform': 'twitter'}, {'platform': 'bluesky'}, {'platform': 'linkedin', 'text': 'Launching with
                deep links: https://letmepost.dev'}], 'text': 'Shipped multi-target publishing today.'}

        Attributes:
            targets (list[PostTarget]):
            text (str | Unset): Default text applied to any target that omits its own `text`.
            media (list[MediaInput] | Unset): Default media applied to any target that omits its own `media`.
            first_comment (FirstComment | Unset): Auto-posted reply to the published post. Bluesky-only today; ignored on
                platforms that don't support it.
            publish_now (bool | Unset): Explicit immediate-publish mode. Mutually exclusive with `scheduledAt`
                (`mode_conflict`). When neither is set the request publishes immediately.
            scheduled_at (datetime.datetime | Unset): ISO-8601 timestamp at least 1 second in the future. When set, every
                target row is queued and the response is 202. Scheduled posts accept text and media (media refs persist and the
                worker reads them back at fire time); `firstComment` (rule `scheduledAt.no_first_comment`) and Bluesky reply
                threading (rule `scheduledAt.no_bluesky_reply`) require an immediate publish. Example: 2026-06-01T12:00:00.000Z.
            profile_id (UUID | Unset): Profile scope for this batch. Use to target a specific workspace when the API key or
                OAuth token is org-wide. Forbidden when the key is already scoped to a different profile (rule
                `profile.scope_mismatch`). Omit to fall back to the key's bound profile.
    """

    targets: list[PostTarget]
    text: str | Unset = UNSET
    media: list[MediaInput] | Unset = UNSET
    first_comment: FirstComment | Unset = UNSET
    publish_now: bool | Unset = UNSET
    scheduled_at: datetime.datetime | Unset = UNSET
    profile_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)

        text = self.text

        media: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.media, Unset):
            media = []
            for media_item_data in self.media:
                media_item = media_item_data.to_dict()
                media.append(media_item)

        first_comment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.first_comment, Unset):
            first_comment = self.first_comment.to_dict()

        publish_now = self.publish_now

        scheduled_at: str | Unset = UNSET
        if not isinstance(self.scheduled_at, Unset):
            scheduled_at = self.scheduled_at.isoformat()

        profile_id: str | Unset = UNSET
        if not isinstance(self.profile_id, Unset):
            profile_id = str(self.profile_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "targets": targets,
            }
        )
        if text is not UNSET:
            field_dict["text"] = text
        if media is not UNSET:
            field_dict["media"] = media
        if first_comment is not UNSET:
            field_dict["firstComment"] = first_comment
        if publish_now is not UNSET:
            field_dict["publishNow"] = publish_now
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.first_comment import FirstComment
        from ..models.media_input import MediaInput
        from ..models.post_target import PostTarget

        d = dict(src_dict)
        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = PostTarget.from_dict(targets_item_data)

            targets.append(targets_item)

        text = d.pop("text", UNSET)

        _media = d.pop("media", UNSET)
        media: list[MediaInput] | Unset = UNSET
        if _media is not UNSET:
            media = []
            for media_item_data in _media:
                media_item = MediaInput.from_dict(media_item_data)

                media.append(media_item)

        _first_comment = d.pop("firstComment", UNSET)
        first_comment: FirstComment | Unset
        if isinstance(_first_comment, Unset):
            first_comment = UNSET
        else:
            first_comment = FirstComment.from_dict(_first_comment)

        publish_now = d.pop("publishNow", UNSET)

        _scheduled_at = d.pop("scheduledAt", UNSET)
        scheduled_at: datetime.datetime | Unset
        if isinstance(_scheduled_at, Unset):
            scheduled_at = UNSET
        else:
            scheduled_at = datetime.datetime.fromisoformat(_scheduled_at)

        _profile_id = d.pop("profileId", UNSET)
        profile_id: UUID | Unset
        if isinstance(_profile_id, Unset):
            profile_id = UNSET
        else:
            profile_id = UUID(_profile_id)

        create_post_request = cls(
            targets=targets,
            text=text,
            media=media,
            first_comment=first_comment,
            publish_now=publish_now,
            scheduled_at=scheduled_at,
            profile_id=profile_id,
        )

        create_post_request.additional_properties = d
        return create_post_request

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
