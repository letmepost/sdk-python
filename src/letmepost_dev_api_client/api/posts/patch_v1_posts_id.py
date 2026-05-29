from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.patch_v1_posts_id_body import PatchV1PostsIdBody
from ...models.post import Post
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: PatchV1PostsIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/posts/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ApiError | Post | None:
    if response.status_code == 200:
        response_200 = Post.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ApiError | Post]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchV1PostsIdBody,
) -> Response[ApiError | Post]:
    """Reschedule a queued post

     Move a scheduled post to a new firing time. Only allowed when `status=queued` AND `scheduledAt` is
    still in the future — once a post enters `publishing` or any terminal state, the window closes and
    the request returns `409`.

    The operation is atomic: the API replaces the BullMQ job (removes the old delayed job, enqueues a
    new one at the updated delay) and only persists the new `scheduledAt` if the queue swap succeeded. A
    `post.rescheduled` webhook fires on success, carrying both the old and new timestamps.

    Args:
        id (str):
        body (PatchV1PostsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Post]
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
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchV1PostsIdBody,
) -> ApiError | Post | None:
    """Reschedule a queued post

     Move a scheduled post to a new firing time. Only allowed when `status=queued` AND `scheduledAt` is
    still in the future — once a post enters `publishing` or any terminal state, the window closes and
    the request returns `409`.

    The operation is atomic: the API replaces the BullMQ job (removes the old delayed job, enqueues a
    new one at the updated delay) and only persists the new `scheduledAt` if the queue swap succeeded. A
    `post.rescheduled` webhook fires on success, carrying both the old and new timestamps.

    Args:
        id (str):
        body (PatchV1PostsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Post
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchV1PostsIdBody,
) -> Response[ApiError | Post]:
    """Reschedule a queued post

     Move a scheduled post to a new firing time. Only allowed when `status=queued` AND `scheduledAt` is
    still in the future — once a post enters `publishing` or any terminal state, the window closes and
    the request returns `409`.

    The operation is atomic: the API replaces the BullMQ job (removes the old delayed job, enqueues a
    new one at the updated delay) and only persists the new `scheduledAt` if the queue swap succeeded. A
    `post.rescheduled` webhook fires on success, carrying both the old and new timestamps.

    Args:
        id (str):
        body (PatchV1PostsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Post]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PatchV1PostsIdBody,
) -> ApiError | Post | None:
    """Reschedule a queued post

     Move a scheduled post to a new firing time. Only allowed when `status=queued` AND `scheduledAt` is
    still in the future — once a post enters `publishing` or any terminal state, the window closes and
    the request returns `409`.

    The operation is atomic: the API replaces the BullMQ job (removes the old delayed job, enqueues a
    new one at the updated delay) and only persists the new `scheduledAt` if the queue swap succeeded. A
    `post.rescheduled` webhook fires on success, carrying both the old and new timestamps.

    Args:
        id (str):
        body (PatchV1PostsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Post
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
