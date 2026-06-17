from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.connect_descriptor_response import ConnectDescriptorResponse
from ...models.platform import Platform
from ...models.post_v1_accounts_connect_platform_body import PostV1AccountsConnectPlatformBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    platform: Platform,
    *,
    body: PostV1AccountsConnectPlatformBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/accounts/connect/{platform}".format(
            platform=quote(str(platform), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ConnectDescriptorResponse | None:
    if response.status_code == 200:
        response_200 = ConnectDescriptorResponse.from_dict(response.json())

        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ConnectDescriptorResponse]:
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
    body: PostV1AccountsConnectPlatformBody | Unset = UNSET,
) -> Response[ApiError | ConnectDescriptorResponse]:
    """Start a connect flow

     Dashboard session only. Returns a `ConnectDescriptor` describing how to finish the connect — an
    OAuth authorization URL for OAuth platforms, or a credentials form schema for Bluesky. Programmatic
    API keys cannot mint OAuth state.

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ConnectDescriptorResponse]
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
    body: PostV1AccountsConnectPlatformBody | Unset = UNSET,
) -> ApiError | ConnectDescriptorResponse | None:
    """Start a connect flow

     Dashboard session only. Returns a `ConnectDescriptor` describing how to finish the connect — an
    OAuth authorization URL for OAuth platforms, or a credentials form schema for Bluesky. Programmatic
    API keys cannot mint OAuth state.

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ConnectDescriptorResponse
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
    body: PostV1AccountsConnectPlatformBody | Unset = UNSET,
) -> Response[ApiError | ConnectDescriptorResponse]:
    """Start a connect flow

     Dashboard session only. Returns a `ConnectDescriptor` describing how to finish the connect — an
    OAuth authorization URL for OAuth platforms, or a credentials form schema for Bluesky. Programmatic
    API keys cannot mint OAuth state.

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ConnectDescriptorResponse]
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
    body: PostV1AccountsConnectPlatformBody | Unset = UNSET,
) -> ApiError | ConnectDescriptorResponse | None:
    """Start a connect flow

     Dashboard session only. Returns a `ConnectDescriptor` describing how to finish the connect — an
    OAuth authorization URL for OAuth platforms, or a credentials form schema for Bluesky. Programmatic
    API keys cannot mint OAuth state.

    Args:
        platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect
            requests return `platform_not_enabled` until approval lands.
        body (PostV1AccountsConnectPlatformBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ConnectDescriptorResponse
    """

    return (
        await asyncio_detailed(
            platform=platform,
            client=client,
            body=body,
        )
    ).parsed
