from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.target_options_type_4_platform import TargetOptionsType4Platform
from ..types import UNSET, Unset

T = TypeVar("T", bound="TargetOptionsType4")


@_attrs_define
class TargetOptionsType4:
    """
    Attributes:
        platform (TargetOptionsType4Platform):
        reply_to_uri (str | Unset): AT-URI of the post being replied to. Must be sent together with `replyToCid` (a
            strong ref to the parent).
        reply_to_cid (str | Unset): CID of the post being replied to. Must be sent together with `replyToUri`.
        reply_root_uri (str | Unset): AT-URI of the thread root. Must be sent together with `replyRootCid` and requires
            `replyToUri` + `replyToCid`. Omit to reply to a top-level post — root defaults to the parent.
        reply_root_cid (str | Unset): CID of the thread root. Must be sent together with `replyRootUri`.
    """

    platform: TargetOptionsType4Platform
    reply_to_uri: str | Unset = UNSET
    reply_to_cid: str | Unset = UNSET
    reply_root_uri: str | Unset = UNSET
    reply_root_cid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        reply_to_uri = self.reply_to_uri

        reply_to_cid = self.reply_to_cid

        reply_root_uri = self.reply_root_uri

        reply_root_cid = self.reply_root_cid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
            }
        )
        if reply_to_uri is not UNSET:
            field_dict["replyToUri"] = reply_to_uri
        if reply_to_cid is not UNSET:
            field_dict["replyToCid"] = reply_to_cid
        if reply_root_uri is not UNSET:
            field_dict["replyRootUri"] = reply_root_uri
        if reply_root_cid is not UNSET:
            field_dict["replyRootCid"] = reply_root_cid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        platform = TargetOptionsType4Platform(d.pop("platform"))

        reply_to_uri = d.pop("replyToUri", UNSET)

        reply_to_cid = d.pop("replyToCid", UNSET)

        reply_root_uri = d.pop("replyRootUri", UNSET)

        reply_root_cid = d.pop("replyRootCid", UNSET)

        target_options_type_4 = cls(
            platform=platform,
            reply_to_uri=reply_to_uri,
            reply_to_cid=reply_to_cid,
            reply_root_uri=reply_root_uri,
            reply_root_cid=reply_root_cid,
        )

        target_options_type_4.additional_properties = d
        return target_options_type_4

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
