from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_mc_sale_listings_error import ListMcSaleListingsErrorBody, list_mc_sale_listings_error_mapper
from ..models.mc_sale_listings_feed_response import McSaleListingsFeedResponse
from ..server.server import Server


class McSaleListings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = McSaleListingsWithRawResponse(client, server, auth)

    def list_mc_sale_listings(
        self,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        source: str | None = None,
        posted_after: RFC3339DateTime | None = None,
        posted_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_price: float | None = None,
        max_price: float | None = None,
        amazon_status: str | None = None,
        highway_setup: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> McSaleListingsFeedResponse:
        """Cursor-paginated feed of raw listings across all monitored sale channels and marketplaces, independent of
        carrier resolution. Ordered posted-at descending; follow next_cursor until has_more is false. Offset/page params
        return 400.

        Args:
            limit: Value sent with the request.
            cursor: Opaque next_cursor from a previous response
            source: Comma-separated subset of: facebook_group, facebook_page, telegram, mcxchange, bizbuysell
            posted_after: Value sent with the request.
            posted_before: Value sent with the request.
            state: 2-letter authority state extracted from the post
            min_price: Only listings with a parsed price >= this (parsed prices are bounded $1-$1M)
            max_price: Value sent with the request.
            amazon_status: Live | Suspended | Not Applicable — sources without Amazon metadata are excluded when set
            highway_setup: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of the raw listings feed

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_mc_sale_listings(
                limit=limit,
                cursor=cursor,
                source=source,
                posted_after=posted_after,
                posted_before=posted_before,
                state=state,
                min_price=min_price,
                max_price=max_price,
                amazon_status=amazon_status,
                highway_setup=highway_setup,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> McSaleListingsWithRawResponse:
        return self._with_raw_response


class AsyncMcSaleListings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMcSaleListingsWithRawResponse(client, server, auth)

    async def list_mc_sale_listings(
        self,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        source: str | None = None,
        posted_after: RFC3339DateTime | None = None,
        posted_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_price: float | None = None,
        max_price: float | None = None,
        amazon_status: str | None = None,
        highway_setup: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> McSaleListingsFeedResponse:
        """Cursor-paginated feed of raw listings across all monitored sale channels and marketplaces, independent of
        carrier resolution. Ordered posted-at descending; follow next_cursor until has_more is false. Offset/page params
        return 400.

        Args:
            limit: Value sent with the request.
            cursor: Opaque next_cursor from a previous response
            source: Comma-separated subset of: facebook_group, facebook_page, telegram, mcxchange, bizbuysell
            posted_after: Value sent with the request.
            posted_before: Value sent with the request.
            state: 2-letter authority state extracted from the post
            min_price: Only listings with a parsed price >= this (parsed prices are bounded $1-$1M)
            max_price: Value sent with the request.
            amazon_status: Live | Suspended | Not Applicable — sources without Amazon metadata are excluded when set
            highway_setup: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of the raw listings feed

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_mc_sale_listings(
                limit=limit,
                cursor=cursor,
                source=source,
                posted_after=posted_after,
                posted_before=posted_before,
                state=state,
                min_price=min_price,
                max_price=max_price,
                amazon_status=amazon_status,
                highway_setup=highway_setup,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMcSaleListingsWithRawResponse:
        return self._with_raw_response


class McSaleListingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_mc_sale_listings(
        self,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        source: str | None = None,
        posted_after: RFC3339DateTime | None = None,
        posted_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_price: float | None = None,
        max_price: float | None = None,
        amazon_status: str | None = None,
        highway_setup: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[McSaleListingsFeedResponse, ListMcSaleListingsErrorBody]:
        """Cursor-paginated feed of raw listings across all monitored sale channels and marketplaces, independent of
        carrier resolution. Ordered posted-at descending; follow next_cursor until has_more is false. Offset/page params
        return 400.

        Args:
            limit: Value sent with the request.
            cursor: Opaque next_cursor from a previous response
            source: Comma-separated subset of: facebook_group, facebook_page, telegram, mcxchange, bizbuysell
            posted_after: Value sent with the request.
            posted_before: Value sent with the request.
            state: 2-letter authority state extracted from the post
            min_price: Only listings with a parsed price >= this (parsed prices are bounded $1-$1M)
            max_price: Value sent with the request.
            amazon_status: Live | Suspended | Not Applicable — sources without Amazon metadata are excluded when set
            highway_setup: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/mc-sale-listings"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("source", source),
                param[RFC3339DateTime | None]("posted_after", posted_after),
                param[RFC3339DateTime | None]("posted_before", posted_before),
                param[str | None]("state", state),
                param[float | None]("min_price", min_price),
                param[float | None]("max_price", max_price),
                param[str | None]("amazon_status", amazon_status),
                param[bool | None]("highway_setup", highway_setup),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[McSaleListingsFeedResponse],
            error_mapper=list_mc_sale_listings_error_mapper,
            request_options=request_options,
        )


class AsyncMcSaleListingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_mc_sale_listings(
        self,
        *,
        limit: int | None = 25,
        cursor: str | None = None,
        source: str | None = None,
        posted_after: RFC3339DateTime | None = None,
        posted_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_price: float | None = None,
        max_price: float | None = None,
        amazon_status: str | None = None,
        highway_setup: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[McSaleListingsFeedResponse, ListMcSaleListingsErrorBody]:
        """Cursor-paginated feed of raw listings across all monitored sale channels and marketplaces, independent of
        carrier resolution. Ordered posted-at descending; follow next_cursor until has_more is false. Offset/page params
        return 400.

        Args:
            limit: Value sent with the request.
            cursor: Opaque next_cursor from a previous response
            source: Comma-separated subset of: facebook_group, facebook_page, telegram, mcxchange, bizbuysell
            posted_after: Value sent with the request.
            posted_before: Value sent with the request.
            state: 2-letter authority state extracted from the post
            min_price: Only listings with a parsed price >= this (parsed prices are bounded $1-$1M)
            max_price: Value sent with the request.
            amazon_status: Live | Suspended | Not Applicable — sources without Amazon metadata are excluded when set
            highway_setup: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/mc-sale-listings"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("source", source),
                param[RFC3339DateTime | None]("posted_after", posted_after),
                param[RFC3339DateTime | None]("posted_before", posted_before),
                param[str | None]("state", state),
                param[float | None]("min_price", min_price),
                param[float | None]("max_price", max_price),
                param[str | None]("amazon_status", amazon_status),
                param[bool | None]("highway_setup", highway_setup),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[McSaleListingsFeedResponse],
            error_mapper=list_mc_sale_listings_error_mapper,
            request_options=request_options,
        )
