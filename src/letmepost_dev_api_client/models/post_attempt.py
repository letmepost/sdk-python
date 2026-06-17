from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostAttempt")


@_attrs_define
class PostAttempt:
    """
    Attributes:
        id (str):
        attempt_number (int):
        started_at (datetime.datetime):
        finished_at (datetime.datetime | None):
        succeeded (bool):
        error_code (None | str | Unset):
        error_message (None | str | Unset):
        platform_response (Any | Unset):
    """

    id: str
    attempt_number: int
    started_at: datetime.datetime
    finished_at: datetime.datetime | None
    succeeded: bool
    error_code: None | str | Unset = UNSET
    error_message: None | str | Unset = UNSET
    platform_response: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        attempt_number = self.attempt_number

        started_at = self.started_at.isoformat()

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        succeeded = self.succeeded

        error_code: None | str | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        platform_response = self.platform_response

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "attemptNumber": attempt_number,
                "startedAt": started_at,
                "finishedAt": finished_at,
                "succeeded": succeeded,
            }
        )
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if platform_response is not UNSET:
            field_dict["platformResponse"] = platform_response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        attempt_number = d.pop("attemptNumber")

        started_at = datetime.datetime.fromisoformat(d.pop("startedAt"))

        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finishedAt"))

        succeeded = d.pop("succeeded")

        def _parse_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_code = _parse_error_code(d.pop("errorCode", UNSET))

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))

        platform_response = d.pop("platformResponse", UNSET)

        post_attempt = cls(
            id=id,
            attempt_number=attempt_number,
            started_at=started_at,
            finished_at=finished_at,
            succeeded=succeeded,
            error_code=error_code,
            error_message=error_message,
            platform_response=platform_response,
        )

        post_attempt.additional_properties = d
        return post_attempt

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
