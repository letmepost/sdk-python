from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.platform import Platform
from ..models.post_status import PostStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_target_result_error import PostTargetResultError
    from ..models.post_target_result_warnings_item import PostTargetResultWarningsItem


T = TypeVar("T", bound="PostTargetResult")


@_attrs_define
class PostTargetResult:
    """Per-target outcome inside a `CreatePostResponse.results[]`. `error` is set when this target failed; otherwise `uri`
    / `cid` (when the platform exposes them) are set.

        Attributes:
            account_id (str): Echo of the resolved account id for this target.
            platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect requests return
                `platform_not_enabled` until approval lands.
            status (PostStatus): Lifecycle state of a single per-target post row. `canceled` is the terminal state reached
                via `DELETE /v1/posts/{id}` on a queued scheduled post.
            post_id (str | Unset): letmepost-side post row id for this target. Use with `GET /v1/posts/{id}`.
            uri (str | Unset): Platform-native URI (e.g. AT Proto `at://…` for Bluesky, post URN for LinkedIn).
            cid (str | Unset): Content id (Bluesky only).
            first_comment_uri (str | Unset):
            first_comment_cid (str | Unset):
            warnings (list[PostTargetResultWarningsItem] | Unset):
            error (PostTargetResultError | Unset): Per-target failure detail. Present only when `status` is `rejected` or
                `failed`.
    """

    account_id: str
    platform: Platform
    status: PostStatus
    post_id: str | Unset = UNSET
    uri: str | Unset = UNSET
    cid: str | Unset = UNSET
    first_comment_uri: str | Unset = UNSET
    first_comment_cid: str | Unset = UNSET
    warnings: list[PostTargetResultWarningsItem] | Unset = UNSET
    error: PostTargetResultError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        platform = self.platform.value

        status = self.status.value

        post_id = self.post_id

        uri = self.uri

        cid = self.cid

        first_comment_uri = self.first_comment_uri

        first_comment_cid = self.first_comment_cid

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accountId": account_id,
                "platform": platform,
                "status": status,
            }
        )
        if post_id is not UNSET:
            field_dict["postId"] = post_id
        if uri is not UNSET:
            field_dict["uri"] = uri
        if cid is not UNSET:
            field_dict["cid"] = cid
        if first_comment_uri is not UNSET:
            field_dict["firstCommentUri"] = first_comment_uri
        if first_comment_cid is not UNSET:
            field_dict["firstCommentCid"] = first_comment_cid
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_target_result_error import PostTargetResultError
        from ..models.post_target_result_warnings_item import PostTargetResultWarningsItem

        d = dict(src_dict)
        account_id = d.pop("accountId")

        platform = Platform(d.pop("platform"))

        status = PostStatus(d.pop("status"))

        post_id = d.pop("postId", UNSET)

        uri = d.pop("uri", UNSET)

        cid = d.pop("cid", UNSET)

        first_comment_uri = d.pop("firstCommentUri", UNSET)

        first_comment_cid = d.pop("firstCommentCid", UNSET)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[PostTargetResultWarningsItem] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = PostTargetResultWarningsItem.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        _error = d.pop("error", UNSET)
        error: PostTargetResultError | Unset
        if isinstance(_error, Unset):
            error = UNSET
        else:
            error = PostTargetResultError.from_dict(_error)

        post_target_result = cls(
            account_id=account_id,
            platform=platform,
            status=status,
            post_id=post_id,
            uri=uri,
            cid=cid,
            first_comment_uri=first_comment_uri,
            first_comment_cid=first_comment_cid,
            warnings=warnings,
            error=error,
        )

        post_target_result.additional_properties = d
        return post_target_result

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
