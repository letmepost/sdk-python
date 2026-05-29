from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_api_key_request_prefix import CreateApiKeyRequestPrefix
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateApiKeyRequest")


@_attrs_define
class CreateApiKeyRequest:
    """
    Attributes:
        name (str):  Example: ci-publish-key.
        prefix (CreateApiKeyRequestPrefix | Unset):  Default: CreateApiKeyRequestPrefix.LMP_LIVE.
        scopes (list[str] | Unset):
        profile_id (None | Unset | UUID): Optional profile scope. When set, the key only authenticates requests
            targeting that profile; cross-profile reads/writes 404.
    """

    name: str
    prefix: CreateApiKeyRequestPrefix | Unset = CreateApiKeyRequestPrefix.LMP_LIVE
    scopes: list[str] | Unset = UNSET
    profile_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        prefix: str | Unset = UNSET
        if not isinstance(self.prefix, Unset):
            prefix = self.prefix.value

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        profile_id: None | str | Unset
        if isinstance(self.profile_id, Unset):
            profile_id = UNSET
        elif isinstance(self.profile_id, UUID):
            profile_id = str(self.profile_id)
        else:
            profile_id = self.profile_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        _prefix = d.pop("prefix", UNSET)
        prefix: CreateApiKeyRequestPrefix | Unset
        if isinstance(_prefix, Unset):
            prefix = UNSET
        else:
            prefix = CreateApiKeyRequestPrefix(_prefix)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        def _parse_profile_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                profile_id_type_0 = UUID(data)

                return profile_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        profile_id = _parse_profile_id(d.pop("profileId", UNSET))

        create_api_key_request = cls(
            name=name,
            prefix=prefix,
            scopes=scopes,
            profile_id=profile_id,
        )

        create_api_key_request.additional_properties = d
        return create_api_key_request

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
