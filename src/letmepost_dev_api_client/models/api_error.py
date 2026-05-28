from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.api_error_error import ApiErrorError


T = TypeVar("T", bound="ApiError")


@_attrs_define
class ApiError:
    """Stable error envelope. Every non-2xx response uses this shape. `docUrl` is always present; `ruleUrl` is present
    whenever `rule` is set.

        Example:
            {'error': {'code': 'preflight_failed', 'message': 'Bluesky posts are capped at 300 graphemes; this body is
                312.', 'rule': 'bluesky.text.max_graphemes', 'platform': 'bluesky', 'remediation': 'Trim 12 graphemes, or split
                into a thread.', 'docUrl': 'https://docs.letmepost.dev/errors/preflight_failed', 'ruleUrl':
                'https://docs.letmepost.dev/preflight/bluesky-text-max_graphemes', 'requestId':
                'req_01HY6X4AWBJM2K9F2PTQMRD9JQ'}}

        Attributes:
            error (ApiErrorError):
    """

    error: ApiErrorError
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_error_error import ApiErrorError

        d = dict(src_dict)
        error = ApiErrorError.from_dict(d.pop("error"))

        api_error = cls(
            error=error,
        )

        api_error.additional_properties = d
        return api_error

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
