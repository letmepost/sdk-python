from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_media_response import CreateMediaResponse
from ...models.post_v1_media_body import PostV1MediaBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostV1MediaBody,
    profile_id: UUID | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_profile_id: str | Unset = UNSET
    if not isinstance(profile_id, Unset):
        json_profile_id = str(profile_id)
    params["profileId"] = json_profile_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/media",
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CreateMediaResponse | None:
    if response.status_code == 201:
        response_201 = CreateMediaResponse.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = ApiError.from_dict(response.json())

        return response_413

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
) -> Response[ApiError | CreateMediaResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostV1MediaBody,
    profile_id: UUID | Unset = UNSET,
) -> Response[ApiError | CreateMediaResponse]:
    """Upload media (multipart)

     Stream a single `file` part to S3 and get back a `med_…` id to reference from post bodies as `media:
    [{ kind, mediaId }]`.

    The per-file ceiling is 200 MB. Optional `?profileId=` lands the media inside that profile (org-wide
    keys only — profile-scoped keys are pinned to their profile).

    Args:
        profile_id (UUID | Unset):
        body (PostV1MediaBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreateMediaResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        profile_id=profile_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PostV1MediaBody,
    profile_id: UUID | Unset = UNSET,
) -> ApiError | CreateMediaResponse | None:
    """Upload media (multipart)

     Stream a single `file` part to S3 and get back a `med_…` id to reference from post bodies as `media:
    [{ kind, mediaId }]`.

    The per-file ceiling is 200 MB. Optional `?profileId=` lands the media inside that profile (org-wide
    keys only — profile-scoped keys are pinned to their profile).

    Args:
        profile_id (UUID | Unset):
        body (PostV1MediaBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreateMediaResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        profile_id=profile_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostV1MediaBody,
    profile_id: UUID | Unset = UNSET,
) -> Response[ApiError | CreateMediaResponse]:
    """Upload media (multipart)

     Stream a single `file` part to S3 and get back a `med_…` id to reference from post bodies as `media:
    [{ kind, mediaId }]`.

    The per-file ceiling is 200 MB. Optional `?profileId=` lands the media inside that profile (org-wide
    keys only — profile-scoped keys are pinned to their profile).

    Args:
        profile_id (UUID | Unset):
        body (PostV1MediaBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreateMediaResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        profile_id=profile_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostV1MediaBody,
    profile_id: UUID | Unset = UNSET,
) -> ApiError | CreateMediaResponse | None:
    """Upload media (multipart)

     Stream a single `file` part to S3 and get back a `med_…` id to reference from post bodies as `media:
    [{ kind, mediaId }]`.

    The per-file ceiling is 200 MB. Optional `?profileId=` lands the media inside that profile (org-wide
    keys only — profile-scoped keys are pinned to their profile).

    Args:
        profile_id (UUID | Unset):
        body (PostV1MediaBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreateMediaResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            profile_id=profile_id,
        )
    ).parsed
