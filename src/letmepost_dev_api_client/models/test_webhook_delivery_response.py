from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_webhook_delivery_response_sent_event import TestWebhookDeliveryResponseSentEvent


T = TypeVar("T", bound="TestWebhookDeliveryResponse")


@_attrs_define
class TestWebhookDeliveryResponse:
    """
    Attributes:
        delivered (bool):
        status (int | None):
        duration_ms (int):
        delivery_id (str):
        sent_event (TestWebhookDeliveryResponseSentEvent):
        response_body (None | str | Unset):
        non_retryable (bool | Unset):
        error_name (None | str | Unset):
    """

    delivered: bool
    status: int | None
    duration_ms: int
    delivery_id: str
    sent_event: TestWebhookDeliveryResponseSentEvent
    response_body: None | str | Unset = UNSET
    non_retryable: bool | Unset = UNSET
    error_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivered = self.delivered

        status: int | None
        status = self.status

        duration_ms = self.duration_ms

        delivery_id = self.delivery_id

        sent_event = self.sent_event.to_dict()

        response_body: None | str | Unset
        if isinstance(self.response_body, Unset):
            response_body = UNSET
        else:
            response_body = self.response_body

        non_retryable = self.non_retryable

        error_name: None | str | Unset
        if isinstance(self.error_name, Unset):
            error_name = UNSET
        else:
            error_name = self.error_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "delivered": delivered,
                "status": status,
                "durationMs": duration_ms,
                "deliveryId": delivery_id,
                "sentEvent": sent_event,
            }
        )
        if response_body is not UNSET:
            field_dict["responseBody"] = response_body
        if non_retryable is not UNSET:
            field_dict["nonRetryable"] = non_retryable
        if error_name is not UNSET:
            field_dict["errorName"] = error_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_webhook_delivery_response_sent_event import TestWebhookDeliveryResponseSentEvent

        d = dict(src_dict)
        delivered = d.pop("delivered")

        def _parse_status(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        status = _parse_status(d.pop("status"))

        duration_ms = d.pop("durationMs")

        delivery_id = d.pop("deliveryId")

        sent_event = TestWebhookDeliveryResponseSentEvent.from_dict(d.pop("sentEvent"))

        def _parse_response_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response_body = _parse_response_body(d.pop("responseBody", UNSET))

        non_retryable = d.pop("nonRetryable", UNSET)

        def _parse_error_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_name = _parse_error_name(d.pop("errorName", UNSET))

        test_webhook_delivery_response = cls(
            delivered=delivered,
            status=status,
            duration_ms=duration_ms,
            delivery_id=delivery_id,
            sent_event=sent_event,
            response_body=response_body,
            non_retryable=non_retryable,
            error_name=error_name,
        )

        test_webhook_delivery_response.additional_properties = d
        return test_webhook_delivery_response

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
