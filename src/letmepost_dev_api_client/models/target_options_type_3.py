from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.target_options_type_3_platform import TargetOptionsType3Platform
from ..models.target_options_type_3_privacy import TargetOptionsType3Privacy
from ..types import UNSET, Unset

T = TypeVar("T", bound="TargetOptionsType3")


@_attrs_define
class TargetOptionsType3:
    """
    Attributes:
        platform (TargetOptionsType3Platform):
        privacy (TargetOptionsType3Privacy | Unset): Privacy level surfaced to TikTok. Audit/sandbox accounts force
            `self_only`: preflight rewrites `public_to_everyone` / `mutual_follow_friend` to `self_only` and emits a
            `tiktok_audit_self_only` warning. Defaults to `self_only`.
        disable_comment (bool | Unset): Disable comments on the video. Defaults to `false`.
        disable_duet (bool | Unset): Disable Duet on the video. Defaults to `false`.
        disable_stitch (bool | Unset): Disable Stitch on the video. Defaults to `false`.
        brand_content_toggle (bool | Unset): Paid-partnership branded-content disclosure. Mutually exclusive with
            `brandOrganicToggle` (enforced by TikTok at publish); requires the account to have agreed to TikTok's branded-
            content rules. Defaults to `false`.
        brand_organic_toggle (bool | Unset): "Your own brand" branded-content disclosure. Requires the account to have
            agreed to TikTok's branded-content rules. Defaults to `false`.
    """

    platform: TargetOptionsType3Platform
    privacy: TargetOptionsType3Privacy | Unset = UNSET
    disable_comment: bool | Unset = UNSET
    disable_duet: bool | Unset = UNSET
    disable_stitch: bool | Unset = UNSET
    brand_content_toggle: bool | Unset = UNSET
    brand_organic_toggle: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        privacy: str | Unset = UNSET
        if not isinstance(self.privacy, Unset):
            privacy = self.privacy.value

        disable_comment = self.disable_comment

        disable_duet = self.disable_duet

        disable_stitch = self.disable_stitch

        brand_content_toggle = self.brand_content_toggle

        brand_organic_toggle = self.brand_organic_toggle

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
            }
        )
        if privacy is not UNSET:
            field_dict["privacy"] = privacy
        if disable_comment is not UNSET:
            field_dict["disableComment"] = disable_comment
        if disable_duet is not UNSET:
            field_dict["disableDuet"] = disable_duet
        if disable_stitch is not UNSET:
            field_dict["disableStitch"] = disable_stitch
        if brand_content_toggle is not UNSET:
            field_dict["brandContentToggle"] = brand_content_toggle
        if brand_organic_toggle is not UNSET:
            field_dict["brandOrganicToggle"] = brand_organic_toggle

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        platform = TargetOptionsType3Platform(d.pop("platform"))

        _privacy = d.pop("privacy", UNSET)
        privacy: TargetOptionsType3Privacy | Unset
        if isinstance(_privacy, Unset):
            privacy = UNSET
        else:
            privacy = TargetOptionsType3Privacy(_privacy)

        disable_comment = d.pop("disableComment", UNSET)

        disable_duet = d.pop("disableDuet", UNSET)

        disable_stitch = d.pop("disableStitch", UNSET)

        brand_content_toggle = d.pop("brandContentToggle", UNSET)

        brand_organic_toggle = d.pop("brandOrganicToggle", UNSET)

        target_options_type_3 = cls(
            platform=platform,
            privacy=privacy,
            disable_comment=disable_comment,
            disable_duet=disable_duet,
            disable_stitch=disable_stitch,
            brand_content_toggle=brand_content_toggle,
            brand_organic_toggle=brand_organic_toggle,
        )

        target_options_type_3.additional_properties = d
        return target_options_type_3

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
