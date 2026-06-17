from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_post_request import CreatePostRequest
from ...models.create_post_response import CreatePostResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreatePostRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/posts",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CreatePostResponse | None:
    if response.status_code == 200:
        response_200 = CreatePostResponse.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = CreatePostResponse.from_dict(response.json())

        return response_202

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | CreatePostResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreatePostRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | CreatePostResponse]:
    """Publish or schedule a multi-target post

     Publish a single body to up to 25 connected accounts in one call, or schedule the whole batch for a
    future time.

    - **Multi-target only:** the v1 wire shape requires `targets[]`. The legacy `account: {}` single-
    target shape is no longer accepted.
    - **Idempotent:** include `Idempotency-Key`. Replays within 24 hours return the original response.
    - **Preflight:** every documented platform constraint runs locally before the upstream call. Cheap
    shape preflight is atomic across the batch — if any target fails the synchronous checks the whole
    call is rejected as `400 preflight_failed`. Deep checks (URL reachability, MIME sniffing, byte caps)
    run per target and surface inside `results[i].error`, producing a `partial_failed` batch rather than
    a 400.
    - **Errors:** failures use the [stable error envelope](https://letmepost.dev/docs/errors/) — `code`,
    `rule`, `platformResponse`, `remediation`, `docUrl`, `ruleUrl`.

    For per-platform payload differences, see the [platforms
    guides](https://letmepost.dev/docs/platforms/bluesky/).

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreatePostRequest): Multi-target publish request — fans a single body out to up to
            25 connected accounts in one call. The legacy single-target `account: {}` shape is no
            longer accepted. Example: {'targets': [{'platform': 'twitter'}, {'platform': 'bluesky'},
            {'platform': 'linkedin', 'text': 'Launching with deep links: https://letmepost.dev'}],
            'text': 'Shipped multi-target publishing today.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreatePostResponse]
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
    body: CreatePostRequest,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | CreatePostResponse | None:
    """Publish or schedule a multi-target post

     Publish a single body to up to 25 connected accounts in one call, or schedule the whole batch for a
    future time.

    - **Multi-target only:** the v1 wire shape requires `targets[]`. The legacy `account: {}` single-
    target shape is no longer accepted.
    - **Idempotent:** include `Idempotency-Key`. Replays within 24 hours return the original response.
    - **Preflight:** every documented platform constraint runs locally before the upstream call. Cheap
    shape preflight is atomic across the batch — if any target fails the synchronous checks the whole
    call is rejected as `400 preflight_failed`. Deep checks (URL reachability, MIME sniffing, byte caps)
    run per target and surface inside `results[i].error`, producing a `partial_failed` batch rather than
    a 400.
    - **Errors:** failures use the [stable error envelope](https://letmepost.dev/docs/errors/) — `code`,
    `rule`, `platformResponse`, `remediation`, `docUrl`, `ruleUrl`.

    For per-platform payload differences, see the [platforms
    guides](https://letmepost.dev/docs/platforms/bluesky/).

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreatePostRequest): Multi-target publish request — fans a single body out to up to
            25 connected accounts in one call. The legacy single-target `account: {}` shape is no
            longer accepted. Example: {'targets': [{'platform': 'twitter'}, {'platform': 'bluesky'},
            {'platform': 'linkedin', 'text': 'Launching with deep links: https://letmepost.dev'}],
            'text': 'Shipped multi-target publishing today.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreatePostResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreatePostRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | CreatePostResponse]:
    """Publish or schedule a multi-target post

     Publish a single body to up to 25 connected accounts in one call, or schedule the whole batch for a
    future time.

    - **Multi-target only:** the v1 wire shape requires `targets[]`. The legacy `account: {}` single-
    target shape is no longer accepted.
    - **Idempotent:** include `Idempotency-Key`. Replays within 24 hours return the original response.
    - **Preflight:** every documented platform constraint runs locally before the upstream call. Cheap
    shape preflight is atomic across the batch — if any target fails the synchronous checks the whole
    call is rejected as `400 preflight_failed`. Deep checks (URL reachability, MIME sniffing, byte caps)
    run per target and surface inside `results[i].error`, producing a `partial_failed` batch rather than
    a 400.
    - **Errors:** failures use the [stable error envelope](https://letmepost.dev/docs/errors/) — `code`,
    `rule`, `platformResponse`, `remediation`, `docUrl`, `ruleUrl`.

    For per-platform payload differences, see the [platforms
    guides](https://letmepost.dev/docs/platforms/bluesky/).

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreatePostRequest): Multi-target publish request — fans a single body out to up to
            25 connected accounts in one call. The legacy single-target `account: {}` shape is no
            longer accepted. Example: {'targets': [{'platform': 'twitter'}, {'platform': 'bluesky'},
            {'platform': 'linkedin', 'text': 'Launching with deep links: https://letmepost.dev'}],
            'text': 'Shipped multi-target publishing today.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreatePostResponse]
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
    body: CreatePostRequest,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | CreatePostResponse | None:
    """Publish or schedule a multi-target post

     Publish a single body to up to 25 connected accounts in one call, or schedule the whole batch for a
    future time.

    - **Multi-target only:** the v1 wire shape requires `targets[]`. The legacy `account: {}` single-
    target shape is no longer accepted.
    - **Idempotent:** include `Idempotency-Key`. Replays within 24 hours return the original response.
    - **Preflight:** every documented platform constraint runs locally before the upstream call. Cheap
    shape preflight is atomic across the batch — if any target fails the synchronous checks the whole
    call is rejected as `400 preflight_failed`. Deep checks (URL reachability, MIME sniffing, byte caps)
    run per target and surface inside `results[i].error`, producing a `partial_failed` batch rather than
    a 400.
    - **Errors:** failures use the [stable error envelope](https://letmepost.dev/docs/errors/) — `code`,
    `rule`, `platformResponse`, `remediation`, `docUrl`, `ruleUrl`.

    For per-platform payload differences, see the [platforms
    guides](https://letmepost.dev/docs/platforms/bluesky/).

    Args:
        idempotency_key (str | Unset):  Example: post-launch-2026-05-15-001.
        body (CreatePostRequest): Multi-target publish request — fans a single body out to up to
            25 connected accounts in one call. The legacy single-target `account: {}` shape is no
            longer accepted. Example: {'targets': [{'platform': 'twitter'}, {'platform': 'bluesky'},
            {'platform': 'linkedin', 'text': 'Launching with deep links: https://letmepost.dev'}],
            'text': 'Shipped multi-target publishing today.'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreatePostResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
