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
from ..errors.list_mc_sales_error import ListMcSalesErrorBody, list_mc_sales_error_mapper
from ..models.enums.sort_by_alpha_loops_fmcsa_carrier_data_mc_sales_api import (
    SortByAlphaLoopsFmcsaCarrierDataMcSalesApi,
    SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr,
)
from ..models.enums.sort_order import SortOrder, SortOrderOrStr
from ..models.mc_sales_collection_response import McSalesCollectionResponse
from ..server.server import Server


class McSales:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = McSalesWithRawResponse(client, server, auth)

    def list_mc_sales(
        self,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_confidence: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> McSalesCollectionResponse:
        """Paginated collection of every carrier-resolved authority-for-sale record (one row per DOT), same row shape as
        /v1/carriers/{dot_number}/mc-sales. Built for bulk export and incremental sync: pass updated_after with
        sort_by=updated_at&sort_order=asc to sync changes since your last pull.

        Args:
            limit: Value sent with the request.
            page: Value sent with the request.
            sort_by: Value sent with the request.
            sort_order: Value sent with the request.
            created_after: Value sent with the request.
            created_before: Value sent with the request.
            updated_after: Value sent with the request.
            updated_before: Value sent with the request.
            state: 2-letter carrier state
            min_confidence: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of resolved records

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_mc_sales(
                limit=limit,
                page=page,
                sort_by=sort_by,
                sort_order=sort_order,
                created_after=created_after,
                created_before=created_before,
                updated_after=updated_after,
                updated_before=updated_before,
                state=state,
                min_confidence=min_confidence,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> McSalesWithRawResponse:
        return self._with_raw_response


class AsyncMcSales:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMcSalesWithRawResponse(client, server, auth)

    async def list_mc_sales(
        self,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_confidence: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> McSalesCollectionResponse:
        """Paginated collection of every carrier-resolved authority-for-sale record (one row per DOT), same row shape as
        /v1/carriers/{dot_number}/mc-sales. Built for bulk export and incremental sync: pass updated_after with
        sort_by=updated_at&sort_order=asc to sync changes since your last pull.

        Args:
            limit: Value sent with the request.
            page: Value sent with the request.
            sort_by: Value sent with the request.
            sort_order: Value sent with the request.
            created_after: Value sent with the request.
            created_before: Value sent with the request.
            updated_after: Value sent with the request.
            updated_before: Value sent with the request.
            state: 2-letter carrier state
            min_confidence: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of resolved records

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_mc_sales(
                limit=limit,
                page=page,
                sort_by=sort_by,
                sort_order=sort_order,
                created_after=created_after,
                created_before=created_before,
                updated_after=updated_after,
                updated_before=updated_before,
                state=state,
                min_confidence=min_confidence,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMcSalesWithRawResponse:
        return self._with_raw_response


class McSalesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_mc_sales(
        self,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_confidence: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[McSalesCollectionResponse, ListMcSalesErrorBody]:
        """Paginated collection of every carrier-resolved authority-for-sale record (one row per DOT), same row shape as
        /v1/carriers/{dot_number}/mc-sales. Built for bulk export and incremental sync: pass updated_after with
        sort_by=updated_at&sort_order=asc to sync changes since your last pull.

        Args:
            limit: Value sent with the request.
            page: Value sent with the request.
            sort_by: Value sent with the request.
            sort_order: Value sent with the request.
            created_after: Value sent with the request.
            created_before: Value sent with the request.
            updated_after: Value sent with the request.
            updated_before: Value sent with the request.
            state: 2-letter carrier state
            min_confidence: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/mc-sales"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
                param[RFC3339DateTime | None]("created_after", created_after),
                param[RFC3339DateTime | None]("created_before", created_before),
                param[RFC3339DateTime | None]("updated_after", updated_after),
                param[RFC3339DateTime | None]("updated_before", updated_before),
                param[str | None]("state", state),
                param[float | None]("min_confidence", min_confidence),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[McSalesCollectionResponse],
            error_mapper=list_mc_sales_error_mapper,
            request_options=request_options,
        )


class AsyncMcSalesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_mc_sales(
        self,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        state: str | None = None,
        min_confidence: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[McSalesCollectionResponse, ListMcSalesErrorBody]:
        """Paginated collection of every carrier-resolved authority-for-sale record (one row per DOT), same row shape as
        /v1/carriers/{dot_number}/mc-sales. Built for bulk export and incremental sync: pass updated_after with
        sort_by=updated_at&sort_order=asc to sync changes since your last pull.

        Args:
            limit: Value sent with the request.
            page: Value sent with the request.
            sort_by: Value sent with the request.
            sort_order: Value sent with the request.
            created_after: Value sent with the request.
            created_before: Value sent with the request.
            updated_after: Value sent with the request.
            updated_before: Value sent with the request.
            state: 2-letter carrier state
            min_confidence: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/mc-sales"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
                param[RFC3339DateTime | None]("created_after", created_after),
                param[RFC3339DateTime | None]("created_before", created_before),
                param[RFC3339DateTime | None]("updated_after", updated_after),
                param[RFC3339DateTime | None]("updated_before", updated_before),
                param[str | None]("state", state),
                param[float | None]("min_confidence", min_confidence),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[McSalesCollectionResponse],
            error_mapper=list_mc_sales_error_mapper,
            request_options=request_options,
        )
