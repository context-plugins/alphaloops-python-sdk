from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_inspection_violations_error import (
    GetInspectionViolationsErrorBody,
    get_inspection_violations_error_mapper,
)
from ..errors.get_vin_inspection_history_error import (
    GetVinInspectionHistoryErrorBody,
    get_vin_inspection_history_error_mapper,
)
from ..models.vin_inspection_response import VinInspectionResponse
from ..models.violations_response import ViolationsResponse
from ..server.server import Server


class Inspections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InspectionsWithRawResponse(client, server, auth)

    def get_inspection_violations(
        self,
        inspection_id: str,
        *,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ViolationsResponse:
        """Retrieve all violations from a specific roadside inspection. Use the inspection report number returned from
        the Inspections endpoint.

        Args:
            inspection_id: The inspection report number
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated violation records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_inspection_violations(
                inspection_id, page=page, limit=limit, request_options=request_options
            ),
        )

    def get_vin_inspection_history(
        self, vin: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> VinInspectionResponse:
        """Look up the inspection history for a VIN. Returns the unique DOT numbers the VIN has been associated with
        (with last date seen on each), plus the unique FIPS-coded county locations where the VIN has been inspected.
        Capped at the 5,000 most-recent inspections; successful responses are edge-cached for 24h.

        Args:
            vin: Vehicle Identification Number (case-insensitive — normalized to uppercase server-side)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            VIN inspection history aggregated by DOT and location

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_vin_inspection_history(vin, request_options=request_options))

    @property
    def with_raw_response(self) -> InspectionsWithRawResponse:
        return self._with_raw_response


class AsyncInspections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInspectionsWithRawResponse(client, server, auth)

    async def get_inspection_violations(
        self,
        inspection_id: str,
        *,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ViolationsResponse:
        """Retrieve all violations from a specific roadside inspection. Use the inspection report number returned from
        the Inspections endpoint.

        Args:
            inspection_id: The inspection report number
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated violation records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_inspection_violations(
                inspection_id, page=page, limit=limit, request_options=request_options
            ),
        )

    async def get_vin_inspection_history(
        self, vin: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> VinInspectionResponse:
        """Look up the inspection history for a VIN. Returns the unique DOT numbers the VIN has been associated with
        (with last date seen on each), plus the unique FIPS-coded county locations where the VIN has been inspected.
        Capped at the 5,000 most-recent inspections; successful responses are edge-cached for 24h.

        Args:
            vin: Vehicle Identification Number (case-insensitive — normalized to uppercase server-side)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            VIN inspection history aggregated by DOT and location

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_vin_inspection_history(vin, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInspectionsWithRawResponse:
        return self._with_raw_response


class InspectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_inspection_violations(
        self,
        inspection_id: str,
        *,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ViolationsResponse, GetInspectionViolationsErrorBody]:
        """Retrieve all violations from a specific roadside inspection. Use the inspection report number returned from
        the Inspections endpoint.

        Args:
            inspection_id: The inspection report number
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/inspections/{inspection_id}/violations"),
            path_params=[param[str]("inspection_id", inspection_id)],
            query_params=[param[int | None]("page", page), param[int | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ViolationsResponse],
            error_mapper=get_inspection_violations_error_mapper,
            request_options=request_options,
        )

    def get_vin_inspection_history(
        self, vin: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[VinInspectionResponse, GetVinInspectionHistoryErrorBody]:
        """Look up the inspection history for a VIN. Returns the unique DOT numbers the VIN has been associated with
        (with last date seen on each), plus the unique FIPS-coded county locations where the VIN has been inspected.
        Capped at the 5,000 most-recent inspections; successful responses are edge-cached for 24h.

        Args:
            vin: Vehicle Identification Number (case-insensitive — normalized to uppercase server-side)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/inspections/vin/{vin}"),
            path_params=[param[str]("vin", vin)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[VinInspectionResponse],
            error_mapper=get_vin_inspection_history_error_mapper,
            request_options=request_options,
        )


class AsyncInspectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_inspection_violations(
        self,
        inspection_id: str,
        *,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ViolationsResponse, GetInspectionViolationsErrorBody]:
        """Retrieve all violations from a specific roadside inspection. Use the inspection report number returned from
        the Inspections endpoint.

        Args:
            inspection_id: The inspection report number
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/inspections/{inspection_id}/violations"),
            path_params=[param[str]("inspection_id", inspection_id)],
            query_params=[param[int | None]("page", page), param[int | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ViolationsResponse],
            error_mapper=get_inspection_violations_error_mapper,
            request_options=request_options,
        )

    async def get_vin_inspection_history(
        self, vin: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[VinInspectionResponse, GetVinInspectionHistoryErrorBody]:
        """Look up the inspection history for a VIN. Returns the unique DOT numbers the VIN has been associated with
        (with last date seen on each), plus the unique FIPS-coded county locations where the VIN has been inspected.
        Capped at the 5,000 most-recent inspections; successful responses are edge-cached for 24h.

        Args:
            vin: Vehicle Identification Number (case-insensitive — normalized to uppercase server-side)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/inspections/vin/{vin}"),
            path_params=[param[str]("vin", vin)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[VinInspectionResponse],
            error_mapper=get_vin_inspection_history_error_mapper,
            request_options=request_options,
        )
