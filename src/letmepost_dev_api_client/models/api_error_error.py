from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.error_code import ErrorCode
from ..models.platform import Platform
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApiErrorError")


@_attrs_define
class ApiErrorError:
    """
    Attributes:
        code (ErrorCode): Canonical error codes. See https://letmepost.dev/docs/errors/ for per-code documentation.
        message (str): Human-readable summary. Stable enough to log, not stable enough to switch on — switch on `code`
            and `rule`.
        doc_url (str): Link to the docs page for this `code`. Example:
            https://docs.letmepost.dev/errors/preflight_failed.
        request_id (str): Per-request correlation id, also echoed in the `X-Request-Id` response header. Example:
            req_01HY6X4AWBJM2K9F2PTQMRD9JQ.
        rule (str | Unset): The specific preflight rule or validator that failed (e.g. `bluesky.text.max_graphemes`,
            `targets.options.platform_mismatch`). Example: bluesky.text.max_graphemes.
        platform (Platform | Unset): Supported platforms. `tiktok` is currently in App Review — connect requests return
            `platform_not_enabled` until approval lands.
        platform_version (str | Unset): Pinned upstream API version the call targeted (e.g. `graph-v23.0` for Facebook).
        platform_response (Any | Unset): Raw upstream platform response, when available.
        remediation (str | Unset): Actionable next step for the caller — short, imperative.
        rule_url (str | Unset): Link to the docs page for this preflight `rule`. Present whenever `rule` is set.
            Example: https://docs.letmepost.dev/preflight/bluesky-text-max_graphemes.
        trace_id (str | Unset): OpenTelemetry trace id, when tracing is active.
    """

    code: ErrorCode
    message: str
    doc_url: str
    request_id: str
    rule: str | Unset = UNSET
    platform: Platform | Unset = UNSET
    platform_version: str | Unset = UNSET
    platform_response: Any | Unset = UNSET
    remediation: str | Unset = UNSET
    rule_url: str | Unset = UNSET
    trace_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        message = self.message

        doc_url = self.doc_url

        request_id = self.request_id

        rule = self.rule

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

        platform_version = self.platform_version

        platform_response = self.platform_response

        remediation = self.remediation

        rule_url = self.rule_url

        trace_id = self.trace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "message": message,
                "docUrl": doc_url,
                "requestId": request_id,
            }
        )
        if rule is not UNSET:
            field_dict["rule"] = rule
        if platform is not UNSET:
            field_dict["platform"] = platform
        if platform_version is not UNSET:
            field_dict["platformVersion"] = platform_version
        if platform_response is not UNSET:
            field_dict["platformResponse"] = platform_response
        if remediation is not UNSET:
            field_dict["remediation"] = remediation
        if rule_url is not UNSET:
            field_dict["ruleUrl"] = rule_url
        if trace_id is not UNSET:
            field_dict["traceId"] = trace_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = ErrorCode(d.pop("code"))

        message = d.pop("message")

        doc_url = d.pop("docUrl")

        request_id = d.pop("requestId")

        rule = d.pop("rule", UNSET)

        _platform = d.pop("platform", UNSET)
        platform: Platform | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = Platform(_platform)

        platform_version = d.pop("platformVersion", UNSET)

        platform_response = d.pop("platformResponse", UNSET)

        remediation = d.pop("remediation", UNSET)

        rule_url = d.pop("ruleUrl", UNSET)

        trace_id = d.pop("traceId", UNSET)

        api_error_error = cls(
            code=code,
            message=message,
            doc_url=doc_url,
            request_id=request_id,
            rule=rule,
            platform=platform,
            platform_version=platform_version,
            platform_response=platform_response,
            remediation=remediation,
            rule_url=rule_url,
            trace_id=trace_id,
        )

        api_error_error.additional_properties = d
        return api_error_error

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
