from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.error_code import ErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostTargetResultError")


@_attrs_define
class PostTargetResultError:
    """Per-target failure detail. Present only when `status` is `rejected` or `failed`.

    Attributes:
        code (ErrorCode): Canonical error codes. See https://letmepost.dev/docs/errors/ for per-code documentation.
        message (str):
        rule (str | Unset):
        remediation (str | Unset):
        platform_response (Any | Unset):
    """

    code: ErrorCode
    message: str
    rule: str | Unset = UNSET
    remediation: str | Unset = UNSET
    platform_response: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        message = self.message

        rule = self.rule

        remediation = self.remediation

        platform_response = self.platform_response

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "message": message,
            }
        )
        if rule is not UNSET:
            field_dict["rule"] = rule
        if remediation is not UNSET:
            field_dict["remediation"] = remediation
        if platform_response is not UNSET:
            field_dict["platformResponse"] = platform_response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = ErrorCode(d.pop("code"))

        message = d.pop("message")

        rule = d.pop("rule", UNSET)

        remediation = d.pop("remediation", UNSET)

        platform_response = d.pop("platformResponse", UNSET)

        post_target_result_error = cls(
            code=code,
            message=message,
            rule=rule,
            remediation=remediation,
            platform_response=platform_response,
        )

        post_target_result_error.additional_properties = d
        return post_target_result_error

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
