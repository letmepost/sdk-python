from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.target_options_type_0_platform import TargetOptionsType0Platform
from ..types import UNSET, Unset

T = TypeVar("T", bound="TargetOptionsType0")


@_attrs_define
class TargetOptionsType0:
    """
    Attributes:
        platform (TargetOptionsType0Platform):
        reply_to_tweet_id (str | Unset): Reply under this tweet id.
        quote_tweet_id (str | Unset): Quote this tweet id. Mutually exclusive with `replyToTweetId` — X rejects tweets
            that combine the two.
    """

    platform: TargetOptionsType0Platform
    reply_to_tweet_id: str | Unset = UNSET
    quote_tweet_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        reply_to_tweet_id = self.reply_to_tweet_id

        quote_tweet_id = self.quote_tweet_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
            }
        )
        if reply_to_tweet_id is not UNSET:
            field_dict["replyToTweetId"] = reply_to_tweet_id
        if quote_tweet_id is not UNSET:
            field_dict["quoteTweetId"] = quote_tweet_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        platform = TargetOptionsType0Platform(d.pop("platform"))

        reply_to_tweet_id = d.pop("replyToTweetId", UNSET)

        quote_tweet_id = d.pop("quoteTweetId", UNSET)

        target_options_type_0 = cls(
            platform=platform,
            reply_to_tweet_id=reply_to_tweet_id,
            quote_tweet_id=quote_tweet_id,
        )

        target_options_type_0.additional_properties = d
        return target_options_type_0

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
