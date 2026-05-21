from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.media_input_kind import MediaInputKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="MediaInput")


@_attrs_define
class MediaInput:
    """A single media item attached to a post. Exactly one of `mediaId` / `url` / `bytesBase64` must be present.

    Attributes:
        kind (MediaInputKind):
        alt_text (str | Unset): Per-platform alt-text caps apply (e.g. Bluesky 2000, Twitter 1000).
        media_id (str | Unset): References a previous `POST /v1/media` upload. Preferred for production — bytes already
            live on our CDN. Example: med_01HY6X4AWBJM2K9F2PTQMR.
        url (str | Unset): Public URL we fetch from your CDN at publish time. Must respond 200 to anonymous GET.
            Example: https://cdn.example.com/launch.jpg.
        bytes_base_64 (str | Unset): Inline base64. Convenient for tiny images and tests; use `POST /v1/media` for
            anything substantial.
    """

    kind: MediaInputKind
    alt_text: str | Unset = UNSET
    media_id: str | Unset = UNSET
    url: str | Unset = UNSET
    bytes_base_64: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        alt_text = self.alt_text

        media_id = self.media_id

        url = self.url

        bytes_base_64 = self.bytes_base_64

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if alt_text is not UNSET:
            field_dict["altText"] = alt_text
        if media_id is not UNSET:
            field_dict["mediaId"] = media_id
        if url is not UNSET:
            field_dict["url"] = url
        if bytes_base_64 is not UNSET:
            field_dict["bytesBase64"] = bytes_base_64

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MediaInputKind(d.pop("kind"))

        alt_text = d.pop("altText", UNSET)

        media_id = d.pop("mediaId", UNSET)

        url = d.pop("url", UNSET)

        bytes_base_64 = d.pop("bytesBase64", UNSET)

        media_input = cls(
            kind=kind,
            alt_text=alt_text,
            media_id=media_id,
            url=url,
            bytes_base_64=bytes_base_64,
        )

        media_input.additional_properties = d
        return media_input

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
