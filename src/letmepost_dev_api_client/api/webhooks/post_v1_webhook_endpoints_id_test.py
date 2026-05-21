from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.test_webhook_delivery_request import TestWebhookDeliveryRequest
from ...models.test_webhook_delivery_response import TestWebhookDeliveryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: TestWebhookDeliveryRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhook-endpoints/{id}/test".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | TestWebhookDeliveryResponse | None:
    if response.status_code == 200:
        response_200 = TestWebhookDeliveryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | TestWebhookDeliveryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TestWebhookDeliveryRequest | Unset = UNSET,
) -> Response[ApiError | TestWebhookDeliveryResponse]:
    """Send a synthetic test delivery

     Fires a synthetic event at the endpoint URL synchronously and returns what the consumer responded —
    bypasses the BullMQ delivery queue on purpose so operators get immediate feedback. The real signing
    secret is used; the consumer's HMAC verification path is identical to production.

    Args:
        id (UUID):
        body (TestWebhookDeliveryRequest | Unset): Default body sends a synthetic `post.published`
            event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TestWebhookDeliveryResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TestWebhookDeliveryRequest | Unset = UNSET,
) -> ApiError | TestWebhookDeliveryResponse | None:
    """Send a synthetic test delivery

     Fires a synthetic event at the endpoint URL synchronously and returns what the consumer responded —
    bypasses the BullMQ delivery queue on purpose so operators get immediate feedback. The real signing
    secret is used; the consumer's HMAC verification path is identical to production.

    Args:
        id (UUID):
        body (TestWebhookDeliveryRequest | Unset): Default body sends a synthetic `post.published`
            event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TestWebhookDeliveryResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TestWebhookDeliveryRequest | Unset = UNSET,
) -> Response[ApiError | TestWebhookDeliveryResponse]:
    """Send a synthetic test delivery

     Fires a synthetic event at the endpoint URL synchronously and returns what the consumer responded —
    bypasses the BullMQ delivery queue on purpose so operators get immediate feedback. The real signing
    secret is used; the consumer's HMAC verification path is identical to production.

    Args:
        id (UUID):
        body (TestWebhookDeliveryRequest | Unset): Default body sends a synthetic `post.published`
            event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TestWebhookDeliveryResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: TestWebhookDeliveryRequest | Unset = UNSET,
) -> ApiError | TestWebhookDeliveryResponse | None:
    """Send a synthetic test delivery

     Fires a synthetic event at the endpoint URL synchronously and returns what the consumer responded —
    bypasses the BullMQ delivery queue on purpose so operators get immediate feedback. The real signing
    secret is used; the consumer's HMAC verification path is identical to production.

    Args:
        id (UUID):
        body (TestWebhookDeliveryRequest | Unset): Default body sends a synthetic `post.published`
            event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TestWebhookDeliveryResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
