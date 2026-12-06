from __future__ import annotations

from uuid import UUID, uuid4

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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_custom_data_fields_error import GetCustomDataFieldsErrorBody, get_custom_data_fields_error_mapper
from ..errors.list_custom_data_error import ListCustomDataErrorBody, list_custom_data_error_mapper
from ..errors.lookup_custom_data_error import LookupCustomDataErrorBody, lookup_custom_data_error_mapper
from ..models.custom_data_collection_response import CustomDataCollectionResponse
from ..models.custom_data_fields_response import CustomDataFieldsResponse
from ..models.custom_data_lookup_request import CustomDataLookupRequest, CustomDataLookupRequestDict
from ..models.custom_data_lookup_response import CustomDataLookupResponse
from ..models.enums.sort_by_alpha_loops_fmcsa_carrier_data_custom_data_api import (
    SortByAlphaLoopsFmcsaCarrierDataCustomDataApi,
    SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr,
)
from ..models.enums.sort_order import SortOrder, SortOrderOrStr
from ..server.server import Server


class CustomData:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomDataWithRawResponse(client, server, auth)

    def get_custom_data_fields(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> CustomDataFieldsResponse:
        """Whether custom data is enabled for the calling account, and the schema of the exposed fields. Safe capability
        probe: a key without custom data receives 200 with custom_data_enabled: false, never 403. Call this before using
        the custom-data endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Capability flag and field schema

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                The account’s custom data configuration is invalid. Contact support; retrying will not help. ``error``
                is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_custom_data_fields(request_options=request_options))

    def list_custom_data(
        self,
        *,
        limit: int | None = 100,
        page: int | None = 1,
        cursor: str | None = None,
        dot_number: str | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomDataCollectionResponse:
        """Paginated collection of the account’s custom-data records. Page mode for browsing; cursor (keyset) mode —
        required for full exports — forces dot_number ascending order (lexicographic; dot_number is a string). Use
        updated_after for incremental sync after an initial export. Full exports typically exceed the default daily
        quota; contact support to arrange a limit increase first.

        Args:
            limit: Value sent with the request.
            page: 1-based. Mutually exclusive with cursor (400 if both are sent).
            cursor: Opaque next_cursor from a previous response. Follow until has_more is false.
            dot_number: Comma-separated list of up to 50 DOT numbers (each 1-8 digits); use POST /v1/custom-data/lookup
                for larger batches
            updated_after: ISO-8601; records loaded on/after
            updated_before: ISO-8601; date-only values include the whole day
            sort_by: Ignored in cursor mode; other values return 400
            sort_order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Records with page- or cursor-mode pagination

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Custom data is not enabled for this account. Not an
                auth failure and not transient — do not retry with backoff; probe GET /v1/custom-data/fields instead.
                Too many requests. Check X-RateLimit-Remaining and Retry-After headers. The account’s custom data
                configuration is invalid. Contact support; retrying will not help. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_data(
                limit=limit,
                page=page,
                cursor=cursor,
                dot_number=dot_number,
                updated_after=updated_after,
                updated_before=updated_before,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def lookup_custom_data(
        self,
        body: CustomDataLookupRequest | CustomDataLookupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomDataLookupResponse:
        """Custom-data records for up to 500 DOT numbers in one call. Records come back under the requested DOT number;
        misses are listed in missing_dot_numbers. Optional fields projection narrows the returned custom_data keys.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Batch results with found/missing partition

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Custom data is not enabled for this account. Not an
                auth failure and not transient — do not retry with backoff; probe GET /v1/custom-data/fields instead.
                Too many requests. Check X-RateLimit-Remaining and Retry-After headers. The account’s custom data
                configuration is invalid. Contact support; retrying will not help. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.lookup_custom_data(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CustomDataWithRawResponse:
        return self._with_raw_response


class AsyncCustomData:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomDataWithRawResponse(client, server, auth)

    async def get_custom_data_fields(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomDataFieldsResponse:
        """Whether custom data is enabled for the calling account, and the schema of the exposed fields. Safe capability
        probe: a key without custom data receives 200 with custom_data_enabled: false, never 403. Call this before using
        the custom-data endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Capability flag and field schema

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                The account’s custom data configuration is invalid. Contact support; retrying will not help. ``error``
                is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_custom_data_fields(request_options=request_options))

    async def list_custom_data(
        self,
        *,
        limit: int | None = 100,
        page: int | None = 1,
        cursor: str | None = None,
        dot_number: str | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomDataCollectionResponse:
        """Paginated collection of the account’s custom-data records. Page mode for browsing; cursor (keyset) mode —
        required for full exports — forces dot_number ascending order (lexicographic; dot_number is a string). Use
        updated_after for incremental sync after an initial export. Full exports typically exceed the default daily
        quota; contact support to arrange a limit increase first.

        Args:
            limit: Value sent with the request.
            page: 1-based. Mutually exclusive with cursor (400 if both are sent).
            cursor: Opaque next_cursor from a previous response. Follow until has_more is false.
            dot_number: Comma-separated list of up to 50 DOT numbers (each 1-8 digits); use POST /v1/custom-data/lookup
                for larger batches
            updated_after: ISO-8601; records loaded on/after
            updated_before: ISO-8601; date-only values include the whole day
            sort_by: Ignored in cursor mode; other values return 400
            sort_order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Records with page- or cursor-mode pagination

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Custom data is not enabled for this account. Not an
                auth failure and not transient — do not retry with backoff; probe GET /v1/custom-data/fields instead.
                Too many requests. Check X-RateLimit-Remaining and Retry-After headers. The account’s custom data
                configuration is invalid. Contact support; retrying will not help. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_data(
                limit=limit,
                page=page,
                cursor=cursor,
                dot_number=dot_number,
                updated_after=updated_after,
                updated_before=updated_before,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def lookup_custom_data(
        self,
        body: CustomDataLookupRequest | CustomDataLookupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomDataLookupResponse:
        """Custom-data records for up to 500 DOT numbers in one call. Records come back under the requested DOT number;
        misses are listed in missing_dot_numbers. Optional fields projection narrows the returned custom_data keys.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Batch results with found/missing partition

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Custom data is not enabled for this account. Not an
                auth failure and not transient — do not retry with backoff; probe GET /v1/custom-data/fields instead.
                Too many requests. Check X-RateLimit-Remaining and Retry-After headers. The account’s custom data
                configuration is invalid. Contact support; retrying will not help. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.lookup_custom_data(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCustomDataWithRawResponse:
        return self._with_raw_response


class CustomDataWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_custom_data_fields(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomDataFieldsResponse, GetCustomDataFieldsErrorBody]:
        """Whether custom data is enabled for the calling account, and the schema of the exposed fields. Safe capability
        probe: a key without custom data receives 200 with custom_data_enabled: false, never 403. Call this before using
        the custom-data endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/custom-data/fields"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CustomDataFieldsResponse],
            error_mapper=get_custom_data_fields_error_mapper,
            request_options=request_options,
        )

    def list_custom_data(
        self,
        *,
        limit: int | None = 100,
        page: int | None = 1,
        cursor: str | None = None,
        dot_number: str | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomDataCollectionResponse, ListCustomDataErrorBody]:
        """Paginated collection of the account’s custom-data records. Page mode for browsing; cursor (keyset) mode —
        required for full exports — forces dot_number ascending order (lexicographic; dot_number is a string). Use
        updated_after for incremental sync after an initial export. Full exports typically exceed the default daily
        quota; contact support to arrange a limit increase first.

        Args:
            limit: Value sent with the request.
            page: 1-based. Mutually exclusive with cursor (400 if both are sent).
            cursor: Opaque next_cursor from a previous response. Follow until has_more is false.
            dot_number: Comma-separated list of up to 50 DOT numbers (each 1-8 digits); use POST /v1/custom-data/lookup
                for larger batches
            updated_after: ISO-8601; records loaded on/after
            updated_before: ISO-8601; date-only values include the whole day
            sort_by: Ignored in cursor mode; other values return 400
            sort_order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/custom-data"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[str | None]("cursor", cursor),
                param[str | None]("dot_number", dot_number),
                param[RFC3339DateTime | None]("updated_after", updated_after),
                param[RFC3339DateTime | None]("updated_before", updated_before),
                param[SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CustomDataCollectionResponse],
            error_mapper=list_custom_data_error_mapper,
            request_options=request_options,
        )

    def lookup_custom_data(
        self,
        body: CustomDataLookupRequest | CustomDataLookupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomDataLookupResponse, LookupCustomDataErrorBody]:
        """Custom-data records for up to 500 DOT numbers in one call. Records come back under the requested DOT number;
        misses are listed in missing_dot_numbers. Optional fields projection narrows the returned custom_data keys.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/custom-data/lookup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataLookupRequest | CustomDataLookupRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CustomDataLookupResponse],
            error_mapper=lookup_custom_data_error_mapper,
            request_options=request_options,
        )


class AsyncCustomDataWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_custom_data_fields(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomDataFieldsResponse, GetCustomDataFieldsErrorBody]:
        """Whether custom data is enabled for the calling account, and the schema of the exposed fields. Safe capability
        probe: a key without custom data receives 200 with custom_data_enabled: false, never 403. Call this before using
        the custom-data endpoints.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/custom-data/fields"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CustomDataFieldsResponse],
            error_mapper=get_custom_data_fields_error_mapper,
            request_options=request_options,
        )

    async def list_custom_data(
        self,
        *,
        limit: int | None = 100,
        page: int | None = 1,
        cursor: str | None = None,
        dot_number: str | None = None,
        updated_after: RFC3339DateTime | None = None,
        updated_before: RFC3339DateTime | None = None,
        sort_by: (
            SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None
        ) = SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomDataCollectionResponse, ListCustomDataErrorBody]:
        """Paginated collection of the account’s custom-data records. Page mode for browsing; cursor (keyset) mode —
        required for full exports — forces dot_number ascending order (lexicographic; dot_number is a string). Use
        updated_after for incremental sync after an initial export. Full exports typically exceed the default daily
        quota; contact support to arrange a limit increase first.

        Args:
            limit: Value sent with the request.
            page: 1-based. Mutually exclusive with cursor (400 if both are sent).
            cursor: Opaque next_cursor from a previous response. Follow until has_more is false.
            dot_number: Comma-separated list of up to 50 DOT numbers (each 1-8 digits); use POST /v1/custom-data/lookup
                for larger batches
            updated_after: ISO-8601; records loaded on/after
            updated_before: ISO-8601; date-only values include the whole day
            sort_by: Ignored in cursor mode; other values return 400
            sort_order: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/custom-data"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[str | None]("cursor", cursor),
                param[str | None]("dot_number", dot_number),
                param[RFC3339DateTime | None]("updated_after", updated_after),
                param[RFC3339DateTime | None]("updated_before", updated_before),
                param[SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CustomDataCollectionResponse],
            error_mapper=list_custom_data_error_mapper,
            request_options=request_options,
        )

    async def lookup_custom_data(
        self,
        body: CustomDataLookupRequest | CustomDataLookupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomDataLookupResponse, LookupCustomDataErrorBody]:
        """Custom-data records for up to 500 DOT numbers in one call. Records come back under the requested DOT number;
        misses are listed in missing_dot_numbers. Optional fields projection narrows the returned custom_data keys.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/custom-data/lookup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDataLookupRequest | CustomDataLookupRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CustomDataLookupResponse],
            error_mapper=lookup_custom_data_error_mapper,
            request_options=request_options,
        )
