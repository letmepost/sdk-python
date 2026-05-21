from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.post_v1_accounts_id_pinterest_boards_body import PostV1AccountsIdPinterestBoardsBody
from ...models.post_v1_accounts_id_pinterest_boards_response_200 import PostV1AccountsIdPinterestBoardsResponse200
from ...models.post_v1_accounts_id_pinterest_boards_response_201 import PostV1AccountsIdPinterestBoardsResponse201
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: PostV1AccountsIdPinterestBoardsBody,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/accounts/{id}/pinterest/boards".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201 | None:
    if response.status_code == 200:
        response_200 = PostV1AccountsIdPinterestBoardsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = PostV1AccountsIdPinterestBoardsResponse201.from_dict(response.json())

        return response_201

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

    if response.status_code == 502:
        response_502 = ApiError.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostV1AccountsIdPinterestBoardsBody,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201]:
    """Create a Pinterest board

     Creates a board on the user's Pinterest account without sending them off-site. Optional
    `setAsDefault` lifts the new board id into the account's default in one round-trip. Optional
    `upsert: true` returns the existing board (with `existing: true`) on duplicate-name instead of
    409-ing.

    Args:
        id (UUID):
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (PostV1AccountsIdPinterestBoardsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostV1AccountsIdPinterestBoardsBody,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201 | None:
    """Create a Pinterest board

     Creates a board on the user's Pinterest account without sending them off-site. Optional
    `setAsDefault` lifts the new board id into the account's default in one round-trip. Optional
    `upsert: true` returns the existing board (with `existing: true`) on duplicate-name instead of
    409-ing.

    Args:
        id (UUID):
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (PostV1AccountsIdPinterestBoardsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostV1AccountsIdPinterestBoardsBody,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201]:
    """Create a Pinterest board

     Creates a board on the user's Pinterest account without sending them off-site. Optional
    `setAsDefault` lifts the new board id into the account's default in one round-trip. Optional
    `upsert: true` returns the existing board (with `existing: true`) on duplicate-name instead of
    409-ing.

    Args:
        id (UUID):
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (PostV1AccountsIdPinterestBoardsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostV1AccountsIdPinterestBoardsBody,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201 | None:
    """Create a Pinterest board

     Creates a board on the user's Pinterest account without sending them off-site. Optional
    `setAsDefault` lifts the new board id into the account's default in one round-trip. Optional
    `upsert: true` returns the existing board (with `existing: true`) on duplicate-name instead of
    409-ing.

    Args:
        id (UUID):
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (PostV1AccountsIdPinterestBoardsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PostV1AccountsIdPinterestBoardsResponse200 | PostV1AccountsIdPinterestBoardsResponse201
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
