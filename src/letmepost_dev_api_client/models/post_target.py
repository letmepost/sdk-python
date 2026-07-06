from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.first_comment import FirstComment
    from ..models.media_input import MediaInput
    from ..models.target_options_type_0 import TargetOptionsType0
    from ..models.target_options_type_1 import TargetOptionsType1
    from ..models.target_options_type_2 import TargetOptionsType2
    from ..models.target_options_type_3 import TargetOptionsType3
    from ..models.target_options_type_4 import TargetOptionsType4
    from ..models.target_options_type_5 import TargetOptionsType5
    from ..models.target_options_type_6 import TargetOptionsType6
    from ..models.target_options_type_7 import TargetOptionsType7


T = TypeVar("T", bound="PostTarget")


@_attrs_define
class PostTarget:
    """One target on a multi-target publish. Carries an `accountId`, a `platform` hint, or both (must agree). Per-target
    `text` / `media` / `firstComment` / `options` override the top-level defaults.

        Attributes:
            account_id (UUID | Unset): letmepost platform_account id. When omitted, `platform` must be set and the org must
                have exactly one connected account for that platform.
            platform (Platform | Unset): Supported platforms. `tiktok` is currently in App Review — connect requests return
                `platform_not_enabled` until approval lands.
            text (str | Unset): Per-target text override. Falls back to the top-level `text`.
            media (list[MediaInput] | Unset): Per-target media override. Falls back to the top-level `media`.
            first_comment (FirstComment | Unset): Auto-posted reply to the published post. Bluesky-only today; ignored on
                platforms that don't support it.
            options (TargetOptionsType0 | TargetOptionsType1 | TargetOptionsType2 | TargetOptionsType3 | TargetOptionsType4
                | TargetOptionsType5 | TargetOptionsType6 | TargetOptionsType7 | Unset): Per-target platform options.
                Discriminated on `platform`; the discriminator must match the resolved account's platform or the request fails
                with `targets.options.platform_mismatch`. Replaces the v0 top-level `pinterest` / `threads` / `twitter` keys.
    """

    account_id: UUID | Unset = UNSET
    platform: Platform | Unset = UNSET
    text: str | Unset = UNSET
    media: list[MediaInput] | Unset = UNSET
    first_comment: FirstComment | Unset = UNSET
    options: (
        TargetOptionsType0
        | TargetOptionsType1
        | TargetOptionsType2
        | TargetOptionsType3
        | TargetOptionsType4
        | TargetOptionsType5
        | TargetOptionsType6
        | TargetOptionsType7
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.target_options_type_0 import TargetOptionsType0
        from ..models.target_options_type_1 import TargetOptionsType1
        from ..models.target_options_type_2 import TargetOptionsType2
        from ..models.target_options_type_3 import TargetOptionsType3
        from ..models.target_options_type_4 import TargetOptionsType4
        from ..models.target_options_type_5 import TargetOptionsType5
        from ..models.target_options_type_6 import TargetOptionsType6

        account_id: str | Unset = UNSET
        if not isinstance(self.account_id, Unset):
            account_id = str(self.account_id)

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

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

        options: dict[str, Any] | Unset
        if isinstance(self.options, Unset):
            options = UNSET
        elif isinstance(self.options, TargetOptionsType0):
            options = self.options.to_dict()
        elif isinstance(self.options, TargetOptionsType1):
            options = self.options.to_dict()
        elif isinstance(self.options, TargetOptionsType2):
            options = self.options.to_dict()
        elif isinstance(self.options, TargetOptionsType3):
            options = self.options.to_dict()
        elif isinstance(self.options, TargetOptionsType4):
            options = self.options.to_dict()
        elif isinstance(self.options, TargetOptionsType5):
            options = self.options.to_dict()
        elif isinstance(self.options, TargetOptionsType6):
            options = self.options.to_dict()
        else:
            options = self.options.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if text is not UNSET:
            field_dict["text"] = text
        if media is not UNSET:
            field_dict["media"] = media
        if first_comment is not UNSET:
            field_dict["firstComment"] = first_comment
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.first_comment import FirstComment
        from ..models.media_input import MediaInput
        from ..models.target_options_type_0 import TargetOptionsType0
        from ..models.target_options_type_1 import TargetOptionsType1
        from ..models.target_options_type_2 import TargetOptionsType2
        from ..models.target_options_type_3 import TargetOptionsType3
        from ..models.target_options_type_4 import TargetOptionsType4
        from ..models.target_options_type_5 import TargetOptionsType5
        from ..models.target_options_type_6 import TargetOptionsType6
        from ..models.target_options_type_7 import TargetOptionsType7

        d = dict(src_dict)
        _account_id = d.pop("accountId", UNSET)
        account_id: UUID | Unset
        if isinstance(_account_id, Unset):
            account_id = UNSET
        else:
            account_id = UUID(_account_id)

        _platform = d.pop("platform", UNSET)
        platform: Platform | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = Platform(_platform)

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

        def _parse_options(
            data: object,
        ) -> (
            TargetOptionsType0
            | TargetOptionsType1
            | TargetOptionsType2
            | TargetOptionsType3
            | TargetOptionsType4
            | TargetOptionsType5
            | TargetOptionsType6
            | TargetOptionsType7
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_0 = TargetOptionsType0.from_dict(data)

                return componentsschemas_target_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_1 = TargetOptionsType1.from_dict(data)

                return componentsschemas_target_options_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_2 = TargetOptionsType2.from_dict(data)

                return componentsschemas_target_options_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_3 = TargetOptionsType3.from_dict(data)

                return componentsschemas_target_options_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_4 = TargetOptionsType4.from_dict(data)

                return componentsschemas_target_options_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_5 = TargetOptionsType5.from_dict(data)

                return componentsschemas_target_options_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_target_options_type_6 = TargetOptionsType6.from_dict(data)

                return componentsschemas_target_options_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_target_options_type_7 = TargetOptionsType7.from_dict(data)

            return componentsschemas_target_options_type_7

        options = _parse_options(d.pop("options", UNSET))

        post_target = cls(
            account_id=account_id,
            platform=platform,
            text=text,
            media=media,
            first_comment=first_comment,
            options=options,
        )

        post_target.additional_properties = d
        return post_target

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
