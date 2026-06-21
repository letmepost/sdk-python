from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_webhook_endpoint_request import CreateWebhookEndpointRequest
from ...models.webhook_endpoint_with_secret import WebhookEndpointWithSecret
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateWebhookEndpointRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhook-endpoints",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | WebhookEndpointWithSecret | None:
    if response.status_code == 201:
        response_201 = WebhookEndpointWithSecret.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ApiError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | WebhookEndpointWithSecret]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookEndpointRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | WebhookEndpointWithSecret]:
    """Register a webhook endpoint

     Authenticated with an API key or dashboard session. The `signingSecret` is returned **once** at
    creation and is used to verify the HMAC-SHA256 `X-Letmepost-Signature` header on every delivery. An
    empty `events` array subscribes to every event type.

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreateWebhookEndpointRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | WebhookEndpointWithSecret]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookEndpointRequest,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | WebhookEndpointWithSecret | None:
    """Register a webhook endpoint

     Authenticated with an API key or dashboard session. The `signingSecret` is returned **once** at
    creation and is used to verify the HMAC-SHA256 `X-Letmepost-Signature` header on every delivery. An
    empty `events` array subscribes to every event type.

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreateWebhookEndpointRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | WebhookEndpointWithSecret
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookEndpointRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | WebhookEndpointWithSecret]:
    """Register a webhook endpoint

     Authenticated with an API key or dashboard session. The `signingSecret` is returned **once** at
    creation and is used to verify the HMAC-SHA256 `X-Letmepost-Signature` header on every delivery. An
    empty `events` array subscribes to every event type.

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreateWebhookEndpointRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | WebhookEndpointWithSecret]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateWebhookEndpointRequest,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | WebhookEndpointWithSecret | None:
    """Register a webhook endpoint

     Authenticated with an API key or dashboard session. The `signingSecret` is returned **once** at
    creation and is used to verify the HMAC-SHA256 `X-Letmepost-Signature` header on every delivery. An
    empty `events` array subscribes to every event type.

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreateWebhookEndpointRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | WebhookEndpointWithSecret
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
