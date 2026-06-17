from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account import Account
from ...models.api_error import ApiError
from ...models.platform import Platform
from ...models.post_v1_accounts_connect_platform_complete_body import PostV1AccountsConnectPlatformCompleteBody
from ...types import Response


def _get_kwargs(
    platform: Platform,
    *,
    body: PostV1AccountsConnectPlatformCompleteBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/accounts/connect/{platform}/complete".format(
            platform=quote(str(platform), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Account | ApiError | None:
    if response.status_code == 200:
        response_200 = Account.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Account.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ApiError.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ApiError.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Account | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    platform: Platform,
    *,
    client: AuthenticatedClient | Client,
    body: PostV1AccountsConnectPlatformCompleteBody,
) -> Response[Account | ApiError]:
    """Finish a connect flow

     Dashboard session only. Completes the handshake started by `POST /v1/accounts/connect/{platform}` —
    for OAuth platforms this is invoked from the redirect callback flow; for credentials platforms
    (Bluesky) it carries the credentials in the body. Upserts the platform_accounts row (re-connecting
    the same account rotates the stored token rather than 409-ing).

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformCompleteBody): Provider-specific completion payload —
            see the platform's connect doc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account | ApiError]
    """

    kwargs = _get_kwargs(
        platform=platform,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    platform: Platform,
    *,
    client: AuthenticatedClient | Client,
    body: PostV1AccountsConnectPlatformCompleteBody,
) -> Account | ApiError | None:
    """Finish a connect flow

     Dashboard session only. Completes the handshake started by `POST /v1/accounts/connect/{platform}` —
    for OAuth platforms this is invoked from the redirect callback flow; for credentials platforms
    (Bluesky) it carries the credentials in the body. Upserts the platform_accounts row (re-connecting
    the same account rotates the stored token rather than 409-ing).

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformCompleteBody): Provider-specific completion payload —
            see the platform's connect doc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account | ApiError
    """

    return sync_detailed(
        platform=platform,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    platform: Platform,
    *,
    client: AuthenticatedClient | Client,
    body: PostV1AccountsConnectPlatformCompleteBody,
) -> Response[Account | ApiError]:
    """Finish a connect flow

     Dashboard session only. Completes the handshake started by `POST /v1/accounts/connect/{platform}` —
    for OAuth platforms this is invoked from the redirect callback flow; for credentials platforms
    (Bluesky) it carries the credentials in the body. Upserts the platform_accounts row (re-connecting
    the same account rotates the stored token rather than 409-ing).

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformCompleteBody): Provider-specific completion payload —
            see the platform's connect doc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Account | ApiError]
    """

    kwargs = _get_kwargs(
        platform=platform,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    platform: Platform,
    *,
    client: AuthenticatedClient | Client,
    body: PostV1AccountsConnectPlatformCompleteBody,
) -> Account | ApiError | None:
    """Finish a connect flow

     Dashboard session only. Completes the handshake started by `POST /v1/accounts/connect/{platform}` —
    for OAuth platforms this is invoked from the redirect callback flow; for credentials platforms
    (Bluesky) it carries the credentials in the body. Upserts the platform_accounts row (re-connecting
    the same account rotates the stored token rather than 409-ing).

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformCompleteBody): Provider-specific completion payload —
            see the platform's connect doc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Account | ApiError
    """

    return (
        await asyncio_detailed(
            platform=platform,
            client=client,
            body=body,
        )
    ).parsed
