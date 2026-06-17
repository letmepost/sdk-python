from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_post_response_status import CreatePostResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_target_result import PostTargetResult


T = TypeVar("T", bound="CreatePostResponse")


@_attrs_define
class CreatePostResponse:
    """Batch envelope returned by `POST /v1/posts`. `status` summarizes the per-target outcomes.

    Attributes:
        id (str): Batch id — unique per request, ties the per-target rows together for audit. Example:
            00000000-0000-0000-0000-000000000000.
        status (CreatePostResponseStatus): `queued`: all targets queued for a scheduled publish (202). `published`:
            every target succeeded. `partial_failed`: mixed outcomes. `failed`: every target failed.
        created_at (datetime.datetime):
        results (list[PostTargetResult]):
        scheduled_at (datetime.datetime | Unset): Set when the batch was scheduled (202 responses).
    """

    id: str
    status: CreatePostResponseStatus
    created_at: datetime.datetime
    results: list[PostTargetResult]
    scheduled_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        created_at = self.created_at.isoformat()

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        scheduled_at: str | Unset = UNSET
        if not isinstance(self.scheduled_at, Unset):
            scheduled_at = self.scheduled_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "createdAt": created_at,
                "results": results,
            }
        )
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_target_result import PostTargetResult

        d = dict(src_dict)
        id = d.pop("id")

        status = CreatePostResponseStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = PostTargetResult.from_dict(results_item_data)

            results.append(results_item)

        _scheduled_at = d.pop("scheduledAt", UNSET)
        scheduled_at: datetime.datetime | Unset
        if isinstance(_scheduled_at, Unset):
            scheduled_at = UNSET
        else:
            scheduled_at = datetime.datetime.fromisoformat(_scheduled_at)

        create_post_response = cls(
            id=id,
            status=status,
            created_at=created_at,
            results=results,
            scheduled_at=scheduled_at,
        )

        create_post_response.additional_properties = d
        return create_post_response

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
