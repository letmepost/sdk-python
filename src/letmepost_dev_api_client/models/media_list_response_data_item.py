from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="MediaListResponseDataItem")


@_attrs_define
class MediaListResponseDataItem:
    """
    Attributes:
        id (str):  Example: med_01HY6X4AWBJM2K9F2PTQMR.
        url (str):  Example: https://media.letmepost.dev/prod/orgs/.../med_01HY6X4AWBJM2K9F2PTQMR.jpg.
        content_type (str):  Example: image/jpeg.
        size_bytes (int):
        sha256 (str):
        created_at (datetime.datetime):
        profile_id (str | Unset):
    """

    id: str
    url: str
    content_type: str
    size_bytes: int
    sha256: str
    created_at: datetime.datetime
    profile_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url = self.url

        content_type = self.content_type

        size_bytes = self.size_bytes

        sha256 = self.sha256

        created_at = self.created_at.isoformat()

        profile_id = self.profile_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "url": url,
                "contentType": content_type,
                "sizeBytes": size_bytes,
                "sha256": sha256,
                "createdAt": created_at,
            }
        )
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url")

        content_type = d.pop("contentType")

        size_bytes = d.pop("sizeBytes")

        sha256 = d.pop("sha256")

        created_at = isoparse(d.pop("createdAt"))

        profile_id = d.pop("profileId", UNSET)

        media_list_response_data_item = cls(
            id=id,
            url=url,
            content_type=content_type,
            size_bytes=size_bytes,
            sha256=sha256,
            created_at=created_at,
            profile_id=profile_id,
        )

        media_list_response_data_item.additional_properties = d
        return media_list_response_data_item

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
