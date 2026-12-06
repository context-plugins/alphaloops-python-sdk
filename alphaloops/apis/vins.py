from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.lookup_vins_batch_error import LookupVinsBatchErrorBody, lookup_vins_batch_error_mapper
from ..errors.lookup_vins_error import LookupVinsErrorBody, lookup_vins_error_mapper
from ..models.v1_vins_request import V1VinsRequest, V1VinsRequestDict
from ..models.vins_response import VinsResponse
from ..server.server import Server


class Vins:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VinsWithRawResponse(client, server, auth)

    def lookup_vins(
        self, *, vin: str | None = None, vins: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> VinsResponse:
        """For each VIN, returns its FMCSA inspection-unit history, most recent sighting, every DOT it has been
        associated with, and whether it has ever been listed for sale. Accepts a single VIN or a comma-separated list
        via query params. Max 100 VINs per request; results preserve input order and include misses (found: false).

        Args:
            vin: A single VIN to look up (e.g. ?vin=3AKJHHDR3RSUV5213). Case-insensitive.
            vins: Comma-separated list of VINs (e.g. ?vins=VIN1,VIN2,VIN3). Max 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-VIN lookup results in input order

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.lookup_vins(vin=vin, vins=vins, request_options=request_options))

    def lookup_vins_batch(
        self, body: V1VinsRequest | V1VinsRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> VinsResponse:
        """Batch form of the VIN lookup. Send a JSON array of VINs in the request body. Max 100 VINs per request;
        results preserve input order and include misses (found: false).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-VIN lookup results in input order

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.lookup_vins_batch(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VinsWithRawResponse:
        return self._with_raw_response


class AsyncVins:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVinsWithRawResponse(client, server, auth)

    async def lookup_vins(
        self,
        *,
        vin: str | None = None,
        vins: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> VinsResponse:
        """For each VIN, returns its FMCSA inspection-unit history, most recent sighting, every DOT it has been
        associated with, and whether it has ever been listed for sale. Accepts a single VIN or a comma-separated list
        via query params. Max 100 VINs per request; results preserve input order and include misses (found: false).

        Args:
            vin: A single VIN to look up (e.g. ?vin=3AKJHHDR3RSUV5213). Case-insensitive.
            vins: Comma-separated list of VINs (e.g. ?vins=VIN1,VIN2,VIN3). Max 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-VIN lookup results in input order

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.lookup_vins(vin=vin, vins=vins, request_options=request_options))

    async def lookup_vins_batch(
        self, body: V1VinsRequest | V1VinsRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> VinsResponse:
        """Batch form of the VIN lookup. Send a JSON array of VINs in the request body. Max 100 VINs per request;
        results preserve input order and include misses (found: false).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-VIN lookup results in input order

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.lookup_vins_batch(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVinsWithRawResponse:
        return self._with_raw_response


class VinsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def lookup_vins(
        self, *, vin: str | None = None, vins: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[VinsResponse, LookupVinsErrorBody]:
        """For each VIN, returns its FMCSA inspection-unit history, most recent sighting, every DOT it has been
        associated with, and whether it has ever been listed for sale. Accepts a single VIN or a comma-separated list
        via query params. Max 100 VINs per request; results preserve input order and include misses (found: false).

        Args:
            vin: A single VIN to look up (e.g. ?vin=3AKJHHDR3RSUV5213). Case-insensitive.
            vins: Comma-separated list of VINs (e.g. ?vins=VIN1,VIN2,VIN3). Max 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/vins"),
            query_params=[param[str | None]("vin", vin), param[str | None]("vins", vins)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[VinsResponse],
            error_mapper=lookup_vins_error_mapper,
            request_options=request_options,
        )

    def lookup_vins_batch(
        self, body: V1VinsRequest | V1VinsRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[VinsResponse, LookupVinsBatchErrorBody]:
        """Batch form of the VIN lookup. Send a JSON array of VINs in the request body. Max 100 VINs per request;
        results preserve input order and include misses (found: false).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/vins"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1VinsRequest | V1VinsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[VinsResponse],
            error_mapper=lookup_vins_batch_error_mapper,
            request_options=request_options,
        )


class AsyncVinsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def lookup_vins(
        self,
        *,
        vin: str | None = None,
        vins: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[VinsResponse, LookupVinsErrorBody]:
        """For each VIN, returns its FMCSA inspection-unit history, most recent sighting, every DOT it has been
        associated with, and whether it has ever been listed for sale. Accepts a single VIN or a comma-separated list
        via query params. Max 100 VINs per request; results preserve input order and include misses (found: false).

        Args:
            vin: A single VIN to look up (e.g. ?vin=3AKJHHDR3RSUV5213). Case-insensitive.
            vins: Comma-separated list of VINs (e.g. ?vins=VIN1,VIN2,VIN3). Max 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/vins"),
            query_params=[param[str | None]("vin", vin), param[str | None]("vins", vins)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[VinsResponse],
            error_mapper=lookup_vins_error_mapper,
            request_options=request_options,
        )

    async def lookup_vins_batch(
        self, body: V1VinsRequest | V1VinsRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[VinsResponse, LookupVinsBatchErrorBody]:
        """Batch form of the VIN lookup. Send a JSON array of VINs in the request body. Max 100 VINs per request;
        results preserve input order and include misses (found: false).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/vins"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1VinsRequest | V1VinsRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[VinsResponse],
            error_mapper=lookup_vins_batch_error_mapper,
            request_options=request_options,
        )
