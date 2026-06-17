import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.platform import Platform
from ...models.post_list_response import PostListResponse
from ...models.post_status import PostStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    profile_id: UUID | Unset = UNSET,
    platform: list[Platform] | Unset = UNSET,
    status: list[PostStatus] | Unset = UNSET,
    error_code: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    after: datetime.datetime | Unset = UNSET,
    before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_profile_id: str | Unset = UNSET
    if not isinstance(profile_id, Unset):
        json_profile_id = str(profile_id)
    params["profileId"] = json_profile_id

    json_platform: list[str] | Unset = UNSET
    if not isinstance(platform, Unset):
        json_platform = []
        for platform_item_data in platform:
            platform_item = platform_item_data.value
            json_platform.append(platform_item)

    params["platform"] = json_platform

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item = status_item_data.value
            json_status.append(status_item)

    params["status"] = json_status

    json_error_code: list[str] | Unset = UNSET
    if not isinstance(error_code, Unset):
        json_error_code = error_code

    params["errorCode"] = json_error_code

    params["q"] = q

    json_after: str | Unset = UNSET
    if not isinstance(after, Unset):
        json_after = after.isoformat()
    params["after"] = json_after

    json_before: str | Unset = UNSET
    if not isinstance(before, Unset):
        json_before = before.isoformat()
    params["before"] = json_before

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/posts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PostListResponse | None:
    if response.status_code == 200:
        response_200 = PostListResponse.from_dict(response.json())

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
) -> Response[ApiError | PostListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    profile_id: UUID | Unset = UNSET,
    platform: list[Platform] | Unset = UNSET,
    status: list[PostStatus] | Unset = UNSET,
    error_code: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    after: datetime.datetime | Unset = UNSET,
    before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | PostListResponse]:
    """List posts (post log)

     Cursor-paginated post log scoped to the caller's organization (and profile, when the key is profile-
    scoped). Filters compose. Array filters (`platform`, `status`, `errorCode`) accept either repeated
    query params or comma-separated single values.

    Args:
        profile_id (UUID | Unset):
        platform (list[Platform] | Unset):
        status (list[PostStatus] | Unset):
        error_code (list[str] | Unset):
        q (str | Unset):
        after (datetime.datetime | Unset):
        before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PostListResponse]
    """

    kwargs = _get_kwargs(
        profile_id=profile_id,
        platform=platform,
        status=status,
        error_code=error_code,
        q=q,
        after=after,
        before=before,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    profile_id: UUID | Unset = UNSET,
    platform: list[Platform] | Unset = UNSET,
    status: list[PostStatus] | Unset = UNSET,
    error_code: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    after: datetime.datetime | Unset = UNSET,
    before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> ApiError | PostListResponse | None:
    """List posts (post log)

     Cursor-paginated post log scoped to the caller's organization (and profile, when the key is profile-
    scoped). Filters compose. Array filters (`platform`, `status`, `errorCode`) accept either repeated
    query params or comma-separated single values.

    Args:
        profile_id (UUID | Unset):
        platform (list[Platform] | Unset):
        status (list[PostStatus] | Unset):
        error_code (list[str] | Unset):
        q (str | Unset):
        after (datetime.datetime | Unset):
        before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PostListResponse
    """

    return sync_detailed(
        client=client,
        profile_id=profile_id,
        platform=platform,
        status=status,
        error_code=error_code,
        q=q,
        after=after,
        before=before,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    profile_id: UUID | Unset = UNSET,
    platform: list[Platform] | Unset = UNSET,
    status: list[PostStatus] | Unset = UNSET,
    error_code: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    after: datetime.datetime | Unset = UNSET,
    before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | PostListResponse]:
    """List posts (post log)

     Cursor-paginated post log scoped to the caller's organization (and profile, when the key is profile-
    scoped). Filters compose. Array filters (`platform`, `status`, `errorCode`) accept either repeated
    query params or comma-separated single values.

    Args:
        profile_id (UUID | Unset):
        platform (list[Platform] | Unset):
        status (list[PostStatus] | Unset):
        error_code (list[str] | Unset):
        q (str | Unset):
        after (datetime.datetime | Unset):
        before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PostListResponse]
    """

    kwargs = _get_kwargs(
        profile_id=profile_id,
        platform=platform,
        status=status,
        error_code=error_code,
        q=q,
        after=after,
        before=before,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    profile_id: UUID | Unset = UNSET,
    platform: list[Platform] | Unset = UNSET,
    status: list[PostStatus] | Unset = UNSET,
    error_code: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    after: datetime.datetime | Unset = UNSET,
    before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> ApiError | PostListResponse | None:
    """List posts (post log)

     Cursor-paginated post log scoped to the caller's organization (and profile, when the key is profile-
    scoped). Filters compose. Array filters (`platform`, `status`, `errorCode`) accept either repeated
    query params or comma-separated single values.

    Args:
        profile_id (UUID | Unset):
        platform (list[Platform] | Unset):
        status (list[PostStatus] | Unset):
        error_code (list[str] | Unset):
        q (str | Unset):
        after (datetime.datetime | Unset):
        before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PostListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            profile_id=profile_id,
            platform=platform,
            status=status,
            error_code=error_code,
            q=q,
            after=after,
            before=before,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
