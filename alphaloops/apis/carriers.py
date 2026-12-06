from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_carrier_authority_error import GetCarrierAuthorityErrorBody, get_carrier_authority_error_mapper
from ..errors.get_carrier_by_dot_error import GetCarrierByDotErrorBody, get_carrier_by_dot_error_mapper
from ..errors.get_carrier_by_mc_error import GetCarrierByMcErrorBody, get_carrier_by_mc_error_mapper
from ..errors.get_carrier_connections_error import GetCarrierConnectionsErrorBody, get_carrier_connections_error_mapper
from ..errors.get_carrier_crashes_error import GetCarrierCrashesErrorBody, get_carrier_crashes_error_mapper
from ..errors.get_carrier_custom_data_error import GetCarrierCustomDataErrorBody, get_carrier_custom_data_error_mapper
from ..errors.get_carrier_equipment_for_sale_error import (
    GetCarrierEquipmentForSaleErrorBody,
    get_carrier_equipment_for_sale_error_mapper,
)
from ..errors.get_carrier_inspections_error import GetCarrierInspectionsErrorBody, get_carrier_inspections_error_mapper
from ..errors.get_carrier_insurance_by_mc_error import (
    GetCarrierInsuranceByMcErrorBody,
    get_carrier_insurance_by_mc_error_mapper,
)
from ..errors.get_carrier_insurance_error import GetCarrierInsuranceErrorBody, get_carrier_insurance_error_mapper
from ..errors.get_carrier_mc_sales_error import GetCarrierMcSalesErrorBody, get_carrier_mc_sales_error_mapper
from ..errors.get_carrier_news_error import GetCarrierNewsErrorBody, get_carrier_news_error_mapper
from ..errors.get_carrier_overview_error import GetCarrierOverviewErrorBody, get_carrier_overview_error_mapper
from ..errors.get_carrier_risk_signals_error import (
    GetCarrierRiskSignalsErrorBody,
    get_carrier_risk_signals_error_mapper,
)
from ..errors.get_carrier_safety_benchmark_error import (
    GetCarrierSafetyBenchmarkErrorBody,
    get_carrier_safety_benchmark_error_mapper,
)
from ..errors.get_carrier_safety_benchmark_violations_error import (
    GetCarrierSafetyBenchmarkViolationsErrorBody,
    get_carrier_safety_benchmark_violations_error_mapper,
)
from ..errors.get_carrier_timeline_error import GetCarrierTimelineErrorBody, get_carrier_timeline_error_mapper
from ..errors.get_carrier_trailers_error import GetCarrierTrailersErrorBody, get_carrier_trailers_error_mapper
from ..errors.get_carrier_trucks_error import GetCarrierTrucksErrorBody, get_carrier_trucks_error_mapper
from ..errors.get_similar_carriers_error import GetSimilarCarriersErrorBody, get_similar_carriers_error_mapper
from ..errors.query_carriers_error import QueryCarriersErrorBody, query_carriers_error_mapper
from ..errors.search_carriers_error import SearchCarriersErrorBody, search_carriers_error_mapper
from ..models.authority_response import AuthorityResponse
from ..models.carrier_profile import CarrierProfile
from ..models.carrier_query_request import CarrierQueryRequest, CarrierQueryRequestDict
from ..models.carrier_query_response import CarrierQueryResponse
from ..models.carrier_search_response import CarrierSearchResponse
from ..models.connections_response import ConnectionsResponse
from ..models.crashes_response import CrashesResponse
from ..models.custom_data_carrier_response import CustomDataCarrierResponse
from ..models.enums.severity_fatal import SeverityFatalOrStr
from ..models.enums.sort_by import SortBy, SortByOrStr
from ..models.enums.sort_order_variant_mzkjsf import SortOrderVariantMzkjsf, SortOrderVariantMzkjsfOrStr
from ..models.equipment_for_sale_response import EquipmentForSaleResponse
from ..models.inspections_response import InspectionsResponse
from ..models.insurance_response import InsuranceResponse
from ..models.mc_sales_response import McSalesResponse
from ..models.news_response import NewsResponse
from ..models.overview_response import OverviewResponse
from ..models.risk_signals_response import RiskSignalsResponse
from ..models.safety_benchmark_response import SafetyBenchmarkResponse
from ..models.safety_benchmark_violations_page import SafetyBenchmarkViolationsPage
from ..models.similar_response import SimilarResponse
from ..models.timeline_response import TimelineResponse
from ..models.trailers_response import TrailersResponse
from ..models.trucks_response import TrucksResponse
from ..server.server import Server


class Carriers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CarriersWithRawResponse(client, server, auth)

    def get_carrier_authority(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Returns all authority actions including grants, revocations, and reinstatements.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Authority history records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_authority(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_carrier_by_dot(
        self, dot_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CarrierProfile:
        """Returns the full carrier profile with 200+ fields including identity, authority, safety, fleet, technology
        stack, and contacts. Use the fields parameter to project only the fields you need.

        Args:
            dot_number: The carrier's USDOT number
            fields: Comma-separated list of fields to return (e.g. "legal_name,power_units,latitude,longitude"). Omit to
                return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full carrier profile

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_by_dot(dot_number, fields=fields, request_options=request_options)
        )

    def get_carrier_by_mc(
        self, mc_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CarrierProfile:
        """Returns the full carrier profile (same fields as the DOT lookup). Supports the same ?fields= projection
        parameter.

        Args:
            mc_number: The carrier's MC or MX docket number
            fields: Comma-separated list of fields to return. Omit to return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full carrier profile

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_by_mc(mc_number, fields=fields, request_options=request_options)
        )

    def get_carrier_connections(
        self, dot_number: str, *, limit: int | None = 50, request_options: RequestOptionsOrDict | None = None
    ) -> ConnectionsResponse:
        """Retrieve a carrier's corporate connections graph — shared officers, addresses, phones, emails, and equipment
        linking it to other carriers.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Connection graph nodes and edges

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_connections(dot_number, limit=limit, request_options=request_options)
        )

    def get_carrier_crashes(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        severity: SeverityFatalOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CrashesResponse:
        """Returns reported crash history with details, severity, and contributing factors.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601, e.g. "2024-01-01")
            end_date: Filter to date (ISO 8601, e.g. "2024-12-31")
            severity: Filter by severity
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated crash records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_crashes(
                dot_number,
                start_date=start_date,
                end_date=end_date,
                severity=severity,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_carrier_custom_data(
        self, dot_number: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CustomDataCarrierResponse:
        """The account’s custom-data record for one carrier. A miss returns 200 with found: false, never 404.
        Leading-zero requests are retried with zeros stripped (one direction only); the response echoes the requested
        dot_number.

        Args:
            dot_number: The carrier’s USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Record, or a found: false sentinel

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Custom data is not enabled for this account. Not an
                auth failure and not transient — do not retry with backoff; probe GET /v1/custom-data/fields instead.
                Too many requests. Check X-RateLimit-Remaining and Retry-After headers. The account’s custom data
                configuration is invalid. Contact support; retrying will not help. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_carrier_custom_data(dot_number, request_options=request_options))

    def get_carrier_equipment_for_sale(
        self,
        dot_number: str,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EquipmentForSaleResponse:
        """Cross-references the VINs this carrier has been inspected with against a marketplace dataset of trucks and
        trailers currently (or recently) listed for sale. Returns one row per matching VIN, sorted by most recent
        inspection date. Empty results are common.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 25, max: 200)
            page: Page number (default: 1)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated equipment-marketplace matches

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_equipment_for_sale(
                dot_number, limit=limit, page=page, request_options=request_options
            ),
        )

    def get_carrier_inspections(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InspectionsResponse:
        """Returns roadside inspection history with metadata and out-of-service counts. Use
        /v1/inspections/{inspection_id}/violations to get violation details for a specific inspection.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated inspection records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_inspections(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_carrier_insurance(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InsuranceResponse:
        """Retrieve insurance filings (BIPD, cargo, bond) for a carrier from the FMCSA insurance table. Includes policy
        numbers, coverage limits, and insurer details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code (e.g. BIPD, CARGO, BOND)
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            date_from: Effective date start (ISO date)
            date_to: Effective date end (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated insurance filings

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_insurance(
                dot_number,
                limit=limit,
                page=page,
                sort_by=sort_by,
                sort_order=sort_order,
                insurance_type=insurance_type,
                insurer=insurer,
                min_coverage=min_coverage,
                date_from=date_from,
                date_to=date_to,
                request_options=request_options,
            ),
        )

    def get_carrier_insurance_by_mc(
        self,
        mc_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InsuranceResponse:
        """Retrieve insurance filings by MC docket number. Same response shape and filters as the DOT-based insurance
        endpoint.

        Args:
            mc_number: MC docket number (numeric)
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated insurance filings

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_insurance_by_mc(
                mc_number,
                limit=limit,
                page=page,
                sort_by=sort_by,
                sort_order=sort_order,
                insurance_type=insurance_type,
                insurer=insurer,
                min_coverage=min_coverage,
                request_options=request_options,
            ),
        )

    def get_carrier_mc_sales(
        self, dot_number: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> McSalesResponse:
        """Returns any authority-for-sale listings (Facebook groups, Telegram channels, BizBuySell, etc.) linked to this
        carrier's DOT number, with seller info, asking prices, post URLs, and matching reasoning. Returns found: false
        with mc_sale: null when no listings are linked.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Authority-for-sale listings, or a found: false sentinel when none are linked

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_carrier_mc_sales(dot_number, request_options=request_options))

    def get_carrier_news(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NewsResponse:
        """Returns recent news articles and press mentions related to the carrier.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601)
            end_date: Filter to date (ISO 8601)
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated news articles

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_news(
                dot_number,
                start_date=start_date,
                end_date=end_date,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_carrier_overview(
        self, dot_number: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> OverviewResponse:
        """Returns an AI-generated summary overview of a carrier including key highlights.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI-generated overview and highlights

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_carrier_overview(dot_number, request_options=request_options))

    def get_carrier_risk_signals(
        self,
        dot_number: str,
        *,
        force_refresh: bool | None = False,
        include_equipment: bool | None = True,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RiskSignalsResponse:
        """Aggregated carrier risk assessment in a single call. Returns an AI-generated risk score (0-10) and level,
        plus six signal categories — authority-for-sale listings, equipment-for-sale marketplace matches,
        financial-distress indicators, fraud/chameleon patterns, historical authority/insurance/change-event patterns,
        and recent news sentiment. Each category carries a derived level of "high", "medium", "clear", or "unknown". The
        risk summary is cached; pass force_refresh=true to force regeneration.

        Args:
            dot_number: The carrier's USDOT number
            force_refresh: Set to true to bypass the cached risk summary and regenerate it from current signals
                (slower).
            include_equipment: Set to false to skip the equipment-marketplace VIN lookup for a faster response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scored risk header plus six derived signal categories

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_risk_signals(
                dot_number,
                force_refresh=force_refresh,
                include_equipment=include_equipment,
                request_options=request_options,
            ),
        )

    def get_carrier_safety_benchmark(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        include: str | None = None,
        peer_key: str | None = None,
        violations_limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SafetyBenchmarkResponse:
        """A carrier’s safety standing: a FIXED overall score and letter grade (computed once against the canonical peer
        model — it never changes with the lens) plus a peer comparison re-framed against whichever peer_group you pick.
        Percentiles are always oriented so 100 is best. Check peer_group.reliable before presenting comparisons; thin
        buckets (n < 384) are returned flagged, never hidden. Data refreshes weekly (as_of). 404 no_benchmark means the
        carrier has no inspection history, not an invalid DOT.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            include: Comma-separated subset of: overall, categories, metrics, violations, flags (default: all five)
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            violations_limit: Max inline violation rows; page the /violations sub-resource for the full list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fixed standing plus the requested sections framed by the chosen lens

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Carrier has no inspections and therefore no safety
                benchmark Too many requests. Check X-RateLimit-Remaining and Retry-After headers. ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_safety_benchmark(
                dot_number,
                peer_group=peer_group,
                include=include,
                peer_key=peer_key,
                violations_limit=violations_limit,
                request_options=request_options,
            ),
        )

    def get_carrier_safety_benchmark_violations(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        peer_key: str | None = None,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SafetyBenchmarkViolationsPage:
        """The violations section of the safety benchmark on its own, paginated. Same peer framing and row shape as the
        parent endpoint, sorted worst over-index first.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            limit: Value sent with the request.
            page: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of violation standings

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Carrier has no safety benchmark Too many requests.
                Check X-RateLimit-Remaining and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_safety_benchmark_violations(
                dot_number,
                peer_group=peer_group,
                peer_key=peer_key,
                limit=limit,
                page=page,
                request_options=request_options,
            ),
        )

    def get_carrier_timeline(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        category: str | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TimelineResponse:
        """Merged chronological feed of carrier change events and authority history. Combines field-level changes from
        monthly FMCSA census diffs (contact, address, fleet, operations, authority, people) with authority history
        records.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            category: Comma-separated categories: contact, address, fleet, operations, authority, people
            date_from: Start date (ISO date)
            date_to: End date (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Merged timeline of change events and authority actions

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_timeline(
                dot_number,
                limit=limit,
                offset=offset,
                category=category,
                date_from=date_from,
                date_to=date_to,
                request_options=request_options,
            ),
        )

    def get_carrier_trailers(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrailersResponse:
        """Returns the carrier's registered trailer fleet. Includes VIN, manufacturer, type, and reefer status.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated trailer fleet

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_trailers(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_carrier_trucks(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrucksResponse:
        """Returns the carrier's registered truck fleet. Includes VIN, make, model, engine specs, weight, and
        manufacturing details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated truck fleet

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_carrier_trucks(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_similar_carriers(
        self, dot_number: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> SimilarResponse:
        """Find carriers similar to the specified carrier based on fleet size, location, cargo type, and other
        attributes.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 20, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked list of similar carriers

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_similar_carriers(dot_number, limit=limit, request_options=request_options)
        )

    def query_carriers(
        self,
        body: CarrierQueryRequest | CarrierQueryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CarrierQueryResponse:
        """Filtered search with include/exclude conditions, geo-radius search, sorting, and field projection. No company
        name required — filter by state, fleet size, cargo type, technology, authority status, revenue, and more.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated, optionally field-projected carrier results

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.query_carriers(body, request_options=request_options))

    def search_carriers(
        self,
        company_name: str,
        *,
        domain: str | None = None,
        state: str | None = None,
        city: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CarrierSearchResponse:
        """Match a company to a carrier by name, domain, state, and city. Returns ranked results with a confidence
        score. At minimum, company_name is required.

        Args:
            company_name: Company name to match against (fuzzy matching)
            domain: Company website domain (e.g. "swifttrans.com") — improves match accuracy
            state: State abbreviation (e.g. "TX", "CA")
            city: City name (e.g. "Phoenix", "Dallas")
            page: Page number (default: 1)
            limit: Results per page (default: 10, max: 50)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated search results with confidence scores

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.search_carriers(
                company_name,
                domain=domain,
                state=state,
                city=city,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CarriersWithRawResponse:
        return self._with_raw_response


class AsyncCarriers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCarriersWithRawResponse(client, server, auth)

    async def get_carrier_authority(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorityResponse:
        """Returns all authority actions including grants, revocations, and reinstatements.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Authority history records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_authority(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_carrier_by_dot(
        self, dot_number: str, *, fields: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CarrierProfile:
        """Returns the full carrier profile with 200+ fields including identity, authority, safety, fleet, technology
        stack, and contacts. Use the fields parameter to project only the fields you need.

        Args:
            dot_number: The carrier's USDOT number
            fields: Comma-separated list of fields to return (e.g. "legal_name,power_units,latitude,longitude"). Omit to
                return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full carrier profile

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_by_dot(dot_number, fields=fields, request_options=request_options)
        )

    async def get_carrier_by_mc(
        self, mc_number: str, *, fields: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CarrierProfile:
        """Returns the full carrier profile (same fields as the DOT lookup). Supports the same ?fields= projection
        parameter.

        Args:
            mc_number: The carrier's MC or MX docket number
            fields: Comma-separated list of fields to return. Omit to return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full carrier profile

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_by_mc(mc_number, fields=fields, request_options=request_options)
        )

    async def get_carrier_connections(
        self, dot_number: str, *, limit: int | None = 50, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ConnectionsResponse:
        """Retrieve a carrier's corporate connections graph — shared officers, addresses, phones, emails, and equipment
        linking it to other carriers.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Connection graph nodes and edges

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_connections(
                dot_number, limit=limit, request_options=request_options
            ),
        )

    async def get_carrier_crashes(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        severity: SeverityFatalOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CrashesResponse:
        """Returns reported crash history with details, severity, and contributing factors.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601, e.g. "2024-01-01")
            end_date: Filter to date (ISO 8601, e.g. "2024-12-31")
            severity: Filter by severity
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated crash records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_crashes(
                dot_number,
                start_date=start_date,
                end_date=end_date,
                severity=severity,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_carrier_custom_data(
        self, dot_number: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomDataCarrierResponse:
        """The account’s custom-data record for one carrier. A miss returns 200 with found: false, never 404.
        Leading-zero requests are retried with zeros stripped (one direction only); the response echoes the requested
        dot_number.

        Args:
            dot_number: The carrier’s USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Record, or a found: false sentinel

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Custom data is not enabled for this account. Not an
                auth failure and not transient — do not retry with backoff; probe GET /v1/custom-data/fields instead.
                Too many requests. Check X-RateLimit-Remaining and Retry-After headers. The account’s custom data
                configuration is invalid. Contact support; retrying will not help. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_custom_data(dot_number, request_options=request_options)
        )

    async def get_carrier_equipment_for_sale(
        self,
        dot_number: str,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EquipmentForSaleResponse:
        """Cross-references the VINs this carrier has been inspected with against a marketplace dataset of trucks and
        trailers currently (or recently) listed for sale. Returns one row per matching VIN, sorted by most recent
        inspection date. Empty results are common.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 25, max: 200)
            page: Page number (default: 1)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated equipment-marketplace matches

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_equipment_for_sale(
                dot_number, limit=limit, page=page, request_options=request_options
            ),
        )

    async def get_carrier_inspections(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InspectionsResponse:
        """Returns roadside inspection history with metadata and out-of-service counts. Use
        /v1/inspections/{inspection_id}/violations to get violation details for a specific inspection.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated inspection records

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_inspections(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_carrier_insurance(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InsuranceResponse:
        """Retrieve insurance filings (BIPD, cargo, bond) for a carrier from the FMCSA insurance table. Includes policy
        numbers, coverage limits, and insurer details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code (e.g. BIPD, CARGO, BOND)
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            date_from: Effective date start (ISO date)
            date_to: Effective date end (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated insurance filings

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_insurance(
                dot_number,
                limit=limit,
                page=page,
                sort_by=sort_by,
                sort_order=sort_order,
                insurance_type=insurance_type,
                insurer=insurer,
                min_coverage=min_coverage,
                date_from=date_from,
                date_to=date_to,
                request_options=request_options,
            ),
        )

    async def get_carrier_insurance_by_mc(
        self,
        mc_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InsuranceResponse:
        """Retrieve insurance filings by MC docket number. Same response shape and filters as the DOT-based insurance
        endpoint.

        Args:
            mc_number: MC docket number (numeric)
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated insurance filings

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_insurance_by_mc(
                mc_number,
                limit=limit,
                page=page,
                sort_by=sort_by,
                sort_order=sort_order,
                insurance_type=insurance_type,
                insurer=insurer,
                min_coverage=min_coverage,
                request_options=request_options,
            ),
        )

    async def get_carrier_mc_sales(
        self, dot_number: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> McSalesResponse:
        """Returns any authority-for-sale listings (Facebook groups, Telegram channels, BizBuySell, etc.) linked to this
        carrier's DOT number, with seller info, asking prices, post URLs, and matching reasoning. Returns found: false
        with mc_sale: null when no listings are linked.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Authority-for-sale listings, or a found: false sentinel when none are linked

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_carrier_mc_sales(dot_number, request_options=request_options))

    async def get_carrier_news(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NewsResponse:
        """Returns recent news articles and press mentions related to the carrier.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601)
            end_date: Filter to date (ISO 8601)
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated news articles

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_news(
                dot_number,
                start_date=start_date,
                end_date=end_date,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_carrier_overview(
        self, dot_number: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> OverviewResponse:
        """Returns an AI-generated summary overview of a carrier including key highlights.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI-generated overview and highlights

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_carrier_overview(dot_number, request_options=request_options))

    async def get_carrier_risk_signals(
        self,
        dot_number: str,
        *,
        force_refresh: bool | None = False,
        include_equipment: bool | None = True,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RiskSignalsResponse:
        """Aggregated carrier risk assessment in a single call. Returns an AI-generated risk score (0-10) and level,
        plus six signal categories — authority-for-sale listings, equipment-for-sale marketplace matches,
        financial-distress indicators, fraud/chameleon patterns, historical authority/insurance/change-event patterns,
        and recent news sentiment. Each category carries a derived level of "high", "medium", "clear", or "unknown". The
        risk summary is cached; pass force_refresh=true to force regeneration.

        Args:
            dot_number: The carrier's USDOT number
            force_refresh: Set to true to bypass the cached risk summary and regenerate it from current signals
                (slower).
            include_equipment: Set to false to skip the equipment-marketplace VIN lookup for a faster response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Scored risk header plus six derived signal categories

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_risk_signals(
                dot_number,
                force_refresh=force_refresh,
                include_equipment=include_equipment,
                request_options=request_options,
            ),
        )

    async def get_carrier_safety_benchmark(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        include: str | None = None,
        peer_key: str | None = None,
        violations_limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SafetyBenchmarkResponse:
        """A carrier’s safety standing: a FIXED overall score and letter grade (computed once against the canonical peer
        model — it never changes with the lens) plus a peer comparison re-framed against whichever peer_group you pick.
        Percentiles are always oriented so 100 is best. Check peer_group.reliable before presenting comparisons; thin
        buckets (n < 384) are returned flagged, never hidden. Data refreshes weekly (as_of). 404 no_benchmark means the
        carrier has no inspection history, not an invalid DOT.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            include: Comma-separated subset of: overall, categories, metrics, violations, flags (default: all five)
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            violations_limit: Max inline violation rows; page the /violations sub-resource for the full list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fixed standing plus the requested sections framed by the chosen lens

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Carrier has no inspections and therefore no safety
                benchmark Too many requests. Check X-RateLimit-Remaining and Retry-After headers. ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_safety_benchmark(
                dot_number,
                peer_group=peer_group,
                include=include,
                peer_key=peer_key,
                violations_limit=violations_limit,
                request_options=request_options,
            ),
        )

    async def get_carrier_safety_benchmark_violations(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        peer_key: str | None = None,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SafetyBenchmarkViolationsPage:
        """The violations section of the safety benchmark on its own, paginated. Same peer framing and row shape as the
        parent endpoint, sorted worst over-index first.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            limit: Value sent with the request.
            page: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of violation standings

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Carrier has no safety benchmark Too many requests.
                Check X-RateLimit-Remaining and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_safety_benchmark_violations(
                dot_number,
                peer_group=peer_group,
                peer_key=peer_key,
                limit=limit,
                page=page,
                request_options=request_options,
            ),
        )

    async def get_carrier_timeline(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        category: str | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TimelineResponse:
        """Merged chronological feed of carrier change events and authority history. Combines field-level changes from
        monthly FMCSA census diffs (contact, address, fleet, operations, authority, people) with authority history
        records.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            category: Comma-separated categories: contact, address, fleet, operations, authority, people
            date_from: Start date (ISO date)
            date_to: End date (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Merged timeline of change events and authority actions

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_timeline(
                dot_number,
                limit=limit,
                offset=offset,
                category=category,
                date_from=date_from,
                date_to=date_to,
                request_options=request_options,
            ),
        )

    async def get_carrier_trailers(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrailersResponse:
        """Returns the carrier's registered trailer fleet. Includes VIN, manufacturer, type, and reefer status.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated trailer fleet

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_trailers(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_carrier_trucks(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrucksResponse:
        """Returns the carrier's registered truck fleet. Includes VIN, make, model, engine specs, weight, and
        manufacturing details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated truck fleet

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_carrier_trucks(
                dot_number, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_similar_carriers(
        self, dot_number: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SimilarResponse:
        """Find carriers similar to the specified carrier based on fleet size, location, cargo type, and other
        attributes.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 20, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked list of similar carriers

        Raises:
            ApiError: Invalid or missing API key Carrier does not exist Too many requests. Check X-RateLimit-Remaining
                and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_similar_carriers(dot_number, limit=limit, request_options=request_options)
        )

    async def query_carriers(
        self,
        body: CarrierQueryRequest | CarrierQueryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CarrierQueryResponse:
        """Filtered search with include/exclude conditions, geo-radius search, sorting, and field projection. No company
        name required — filter by state, fleet size, cargo type, technology, authority status, revenue, and more.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated, optionally field-projected carrier results

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.query_carriers(body, request_options=request_options))

    async def search_carriers(
        self,
        company_name: str,
        *,
        domain: str | None = None,
        state: str | None = None,
        city: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CarrierSearchResponse:
        """Match a company to a carrier by name, domain, state, and city. Returns ranked results with a confidence
        score. At minimum, company_name is required.

        Args:
            company_name: Company name to match against (fuzzy matching)
            domain: Company website domain (e.g. "swifttrans.com") — improves match accuracy
            state: State abbreviation (e.g. "TX", "CA")
            city: City name (e.g. "Phoenix", "Dallas")
            page: Page number (default: 1)
            limit: Results per page (default: 10, max: 50)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated search results with confidence scores

        Raises:
            ApiError: Invalid parameters Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and
                Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.search_carriers(
                company_name,
                domain=domain,
                state=state,
                city=city,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCarriersWithRawResponse:
        return self._with_raw_response


class CarriersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_carrier_authority(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, GetCarrierAuthorityErrorBody]:
        """Returns all authority actions including grants, revocations, and reinstatements.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/authority"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[AuthorityResponse],
            error_mapper=get_carrier_authority_error_mapper,
            request_options=request_options,
        )

    def get_carrier_by_dot(
        self, dot_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CarrierProfile, GetCarrierByDotErrorBody]:
        """Returns the full carrier profile with 200+ fields including identity, authority, safety, fleet, technology
        stack, and contacts. Use the fields parameter to project only the fields you need.

        Args:
            dot_number: The carrier's USDOT number
            fields: Comma-separated list of fields to return (e.g. "legal_name,power_units,latitude,longitude"). Omit to
                return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[str | None]("fields", fields)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CarrierProfile],
            error_mapper=get_carrier_by_dot_error_mapper,
            request_options=request_options,
        )

    def get_carrier_by_mc(
        self, mc_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CarrierProfile, GetCarrierByMcErrorBody]:
        """Returns the full carrier profile (same fields as the DOT lookup). Supports the same ?fields= projection
        parameter.

        Args:
            mc_number: The carrier's MC or MX docket number
            fields: Comma-separated list of fields to return. Omit to return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/mc/{mc_number}"),
            path_params=[param[str]("mc_number", mc_number)],
            query_params=[param[str | None]("fields", fields)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CarrierProfile],
            error_mapper=get_carrier_by_mc_error_mapper,
            request_options=request_options,
        )

    def get_carrier_connections(
        self, dot_number: str, *, limit: int | None = 50, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectionsResponse, GetCarrierConnectionsErrorBody]:
        """Retrieve a carrier's corporate connections graph — shared officers, addresses, phones, emails, and equipment
        linking it to other carriers.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/connections"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ConnectionsResponse],
            error_mapper=get_carrier_connections_error_mapper,
            request_options=request_options,
        )

    def get_carrier_crashes(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        severity: SeverityFatalOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CrashesResponse, GetCarrierCrashesErrorBody]:
        """Returns reported crash history with details, severity, and contributing factors.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601, e.g. "2024-01-01")
            end_date: Filter to date (ISO 8601, e.g. "2024-12-31")
            severity: Filter by severity
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/crashes"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[SeverityFatalOrStr | None]("severity", severity),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CrashesResponse],
            error_mapper=get_carrier_crashes_error_mapper,
            request_options=request_options,
        )

    def get_carrier_custom_data(
        self, dot_number: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomDataCarrierResponse, GetCarrierCustomDataErrorBody]:
        """The account’s custom-data record for one carrier. A miss returns 200 with found: false, never 404.
        Leading-zero requests are retried with zeros stripped (one direction only); the response echoes the requested
        dot_number.

        Args:
            dot_number: The carrier’s USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/custom-data"),
            path_params=[param[str]("dot_number", dot_number)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CustomDataCarrierResponse],
            error_mapper=get_carrier_custom_data_error_mapper,
            request_options=request_options,
        )

    def get_carrier_equipment_for_sale(
        self,
        dot_number: str,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EquipmentForSaleResponse, GetCarrierEquipmentForSaleErrorBody]:
        """Cross-references the VINs this carrier has been inspected with against a marketplace dataset of trucks and
        trailers currently (or recently) listed for sale. Returns one row per matching VIN, sorted by most recent
        inspection date. Empty results are common.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 25, max: 200)
            page: Page number (default: 1)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/equipment-for-sale"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("page", page)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EquipmentForSaleResponse],
            error_mapper=get_carrier_equipment_for_sale_error_mapper,
            request_options=request_options,
        )

    def get_carrier_inspections(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InspectionsResponse, GetCarrierInspectionsErrorBody]:
        """Returns roadside inspection history with metadata and out-of-service counts. Use
        /v1/inspections/{inspection_id}/violations to get violation details for a specific inspection.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/inspections"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[InspectionsResponse],
            error_mapper=get_carrier_inspections_error_mapper,
            request_options=request_options,
        )

    def get_carrier_insurance(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InsuranceResponse, GetCarrierInsuranceErrorBody]:
        """Retrieve insurance filings (BIPD, cargo, bond) for a carrier from the FMCSA insurance table. Includes policy
        numbers, coverage limits, and insurer details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code (e.g. BIPD, CARGO, BOND)
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            date_from: Effective date start (ISO date)
            date_to: Effective date end (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/insurance"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortOrderVariantMzkjsfOrStr | None]("sort_order", sort_order),
                param[str | None]("insurance_type", insurance_type),
                param[str | None]("insurer", insurer),
                param[int | None]("min_coverage", min_coverage),
                param[Date | None]("date_from", date_from),
                param[Date | None]("date_to", date_to),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[InsuranceResponse],
            error_mapper=get_carrier_insurance_error_mapper,
            request_options=request_options,
        )

    def get_carrier_insurance_by_mc(
        self,
        mc_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InsuranceResponse, GetCarrierInsuranceByMcErrorBody]:
        """Retrieve insurance filings by MC docket number. Same response shape and filters as the DOT-based insurance
        endpoint.

        Args:
            mc_number: MC docket number (numeric)
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/mc/{mc_number}/insurance"),
            path_params=[param[str]("mc_number", mc_number)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortOrderVariantMzkjsfOrStr | None]("sort_order", sort_order),
                param[str | None]("insurance_type", insurance_type),
                param[str | None]("insurer", insurer),
                param[int | None]("min_coverage", min_coverage),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[InsuranceResponse],
            error_mapper=get_carrier_insurance_by_mc_error_mapper,
            request_options=request_options,
        )

    def get_carrier_mc_sales(
        self, dot_number: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[McSalesResponse, GetCarrierMcSalesErrorBody]:
        """Returns any authority-for-sale listings (Facebook groups, Telegram channels, BizBuySell, etc.) linked to this
        carrier's DOT number, with seller info, asking prices, post URLs, and matching reasoning. Returns found: false
        with mc_sale: null when no listings are linked.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/mc-sales"),
            path_params=[param[int]("dot_number", dot_number)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[McSalesResponse],
            error_mapper=get_carrier_mc_sales_error_mapper,
            request_options=request_options,
        )

    def get_carrier_news(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsResponse, GetCarrierNewsErrorBody]:
        """Returns recent news articles and press mentions related to the carrier.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601)
            end_date: Filter to date (ISO 8601)
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/news"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[NewsResponse],
            error_mapper=get_carrier_news_error_mapper,
            request_options=request_options,
        )

    def get_carrier_overview(
        self, dot_number: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[OverviewResponse, GetCarrierOverviewErrorBody]:
        """Returns an AI-generated summary overview of a carrier including key highlights.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/overview"),
            path_params=[param[str]("dot_number", dot_number)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[OverviewResponse],
            error_mapper=get_carrier_overview_error_mapper,
            request_options=request_options,
        )

    def get_carrier_risk_signals(
        self,
        dot_number: str,
        *,
        force_refresh: bool | None = False,
        include_equipment: bool | None = True,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RiskSignalsResponse, GetCarrierRiskSignalsErrorBody]:
        """Aggregated carrier risk assessment in a single call. Returns an AI-generated risk score (0-10) and level,
        plus six signal categories — authority-for-sale listings, equipment-for-sale marketplace matches,
        financial-distress indicators, fraud/chameleon patterns, historical authority/insurance/change-event patterns,
        and recent news sentiment. Each category carries a derived level of "high", "medium", "clear", or "unknown". The
        risk summary is cached; pass force_refresh=true to force regeneration.

        Args:
            dot_number: The carrier's USDOT number
            force_refresh: Set to true to bypass the cached risk summary and regenerate it from current signals
                (slower).
            include_equipment: Set to false to skip the equipment-marketplace VIN lookup for a faster response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/risk-signals"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[bool | None]("force_refresh", force_refresh),
                param[bool | None]("include_equipment", include_equipment),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RiskSignalsResponse],
            error_mapper=get_carrier_risk_signals_error_mapper,
            request_options=request_options,
        )

    def get_carrier_safety_benchmark(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        include: str | None = None,
        peer_key: str | None = None,
        violations_limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SafetyBenchmarkResponse, GetCarrierSafetyBenchmarkErrorBody]:
        """A carrier’s safety standing: a FIXED overall score and letter grade (computed once against the canonical peer
        model — it never changes with the lens) plus a peer comparison re-framed against whichever peer_group you pick.
        Percentiles are always oriented so 100 is best. Check peer_group.reliable before presenting comparisons; thin
        buckets (n < 384) are returned flagged, never hidden. Data refreshes weekly (as_of). 404 no_benchmark means the
        carrier has no inspection history, not an invalid DOT.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            include: Comma-separated subset of: overall, categories, metrics, violations, flags (default: all five)
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            violations_limit: Max inline violation rows; page the /violations sub-resource for the full list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/safety-benchmark"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[str | None]("peer_group", peer_group),
                param[str | None]("include", include),
                param[str | None]("peer_key", peer_key),
                param[int | None]("violations_limit", violations_limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SafetyBenchmarkResponse],
            error_mapper=get_carrier_safety_benchmark_error_mapper,
            request_options=request_options,
        )

    def get_carrier_safety_benchmark_violations(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        peer_key: str | None = None,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SafetyBenchmarkViolationsPage, GetCarrierSafetyBenchmarkViolationsErrorBody]:
        """The violations section of the safety benchmark on its own, paginated. Same peer framing and row shape as the
        parent endpoint, sorted worst over-index first.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            limit: Value sent with the request.
            page: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/safety-benchmark/violations"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[str | None]("peer_group", peer_group),
                param[str | None]("peer_key", peer_key),
                param[int | None]("limit", limit),
                param[int | None]("page", page),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SafetyBenchmarkViolationsPage],
            error_mapper=get_carrier_safety_benchmark_violations_error_mapper,
            request_options=request_options,
        )

    def get_carrier_timeline(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        category: str | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TimelineResponse, GetCarrierTimelineErrorBody]:
        """Merged chronological feed of carrier change events and authority history. Combines field-level changes from
        monthly FMCSA census diffs (contact, address, fleet, operations, authority, people) with authority history
        records.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            category: Comma-separated categories: contact, address, fleet, operations, authority, people
            date_from: Start date (ISO date)
            date_to: End date (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/timeline"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("category", category),
                param[Date | None]("date_from", date_from),
                param[Date | None]("date_to", date_to),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TimelineResponse],
            error_mapper=get_carrier_timeline_error_mapper,
            request_options=request_options,
        )

    def get_carrier_trailers(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrailersResponse, GetCarrierTrailersErrorBody]:
        """Returns the carrier's registered trailer fleet. Includes VIN, manufacturer, type, and reefer status.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/trailers"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TrailersResponse],
            error_mapper=get_carrier_trailers_error_mapper,
            request_options=request_options,
        )

    def get_carrier_trucks(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrucksResponse, GetCarrierTrucksErrorBody]:
        """Returns the carrier's registered truck fleet. Includes VIN, make, model, engine specs, weight, and
        manufacturing details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/trucks"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TrucksResponse],
            error_mapper=get_carrier_trucks_error_mapper,
            request_options=request_options,
        )

    def get_similar_carriers(
        self, dot_number: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SimilarResponse, GetSimilarCarriersErrorBody]:
        """Find carriers similar to the specified carrier based on fleet size, location, cargo type, and other
        attributes.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 20, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/similar"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SimilarResponse],
            error_mapper=get_similar_carriers_error_mapper,
            request_options=request_options,
        )

    def query_carriers(
        self,
        body: CarrierQueryRequest | CarrierQueryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CarrierQueryResponse, QueryCarriersErrorBody]:
        """Filtered search with include/exclude conditions, geo-radius search, sorting, and field projection. No company
        name required — filter by state, fleet size, cargo type, technology, authority status, revenue, and more.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/carriers/query"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CarrierQueryRequest | CarrierQueryRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CarrierQueryResponse],
            error_mapper=query_carriers_error_mapper,
            request_options=request_options,
        )

    def search_carriers(
        self,
        company_name: str,
        *,
        domain: str | None = None,
        state: str | None = None,
        city: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CarrierSearchResponse, SearchCarriersErrorBody]:
        """Match a company to a carrier by name, domain, state, and city. Returns ranked results with a confidence
        score. At minimum, company_name is required.

        Args:
            company_name: Company name to match against (fuzzy matching)
            domain: Company website domain (e.g. "swifttrans.com") — improves match accuracy
            state: State abbreviation (e.g. "TX", "CA")
            city: City name (e.g. "Phoenix", "Dallas")
            page: Page number (default: 1)
            limit: Results per page (default: 10, max: 50)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/search"),
            query_params=[
                param[str]("company_name", company_name),
                param[str | None]("domain", domain),
                param[str | None]("state", state),
                param[str | None]("city", city),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CarrierSearchResponse],
            error_mapper=search_carriers_error_mapper,
            request_options=request_options,
        )


class AsyncCarriersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_carrier_authority(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorityResponse, GetCarrierAuthorityErrorBody]:
        """Returns all authority actions including grants, revocations, and reinstatements.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/authority"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[AuthorityResponse],
            error_mapper=get_carrier_authority_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_by_dot(
        self, dot_number: str, *, fields: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CarrierProfile, GetCarrierByDotErrorBody]:
        """Returns the full carrier profile with 200+ fields including identity, authority, safety, fleet, technology
        stack, and contacts. Use the fields parameter to project only the fields you need.

        Args:
            dot_number: The carrier's USDOT number
            fields: Comma-separated list of fields to return (e.g. "legal_name,power_units,latitude,longitude"). Omit to
                return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[str | None]("fields", fields)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CarrierProfile],
            error_mapper=get_carrier_by_dot_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_by_mc(
        self, mc_number: str, *, fields: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CarrierProfile, GetCarrierByMcErrorBody]:
        """Returns the full carrier profile (same fields as the DOT lookup). Supports the same ?fields= projection
        parameter.

        Args:
            mc_number: The carrier's MC or MX docket number
            fields: Comma-separated list of fields to return. Omit to return all fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/mc/{mc_number}"),
            path_params=[param[str]("mc_number", mc_number)],
            query_params=[param[str | None]("fields", fields)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CarrierProfile],
            error_mapper=get_carrier_by_mc_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_connections(
        self, dot_number: str, *, limit: int | None = 50, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectionsResponse, GetCarrierConnectionsErrorBody]:
        """Retrieve a carrier's corporate connections graph — shared officers, addresses, phones, emails, and equipment
        linking it to other carriers.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/connections"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ConnectionsResponse],
            error_mapper=get_carrier_connections_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_crashes(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        severity: SeverityFatalOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CrashesResponse, GetCarrierCrashesErrorBody]:
        """Returns reported crash history with details, severity, and contributing factors.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601, e.g. "2024-01-01")
            end_date: Filter to date (ISO 8601, e.g. "2024-12-31")
            severity: Filter by severity
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/crashes"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[SeverityFatalOrStr | None]("severity", severity),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CrashesResponse],
            error_mapper=get_carrier_crashes_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_custom_data(
        self, dot_number: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomDataCarrierResponse, GetCarrierCustomDataErrorBody]:
        """The account’s custom-data record for one carrier. A miss returns 200 with found: false, never 404.
        Leading-zero requests are retried with zeros stripped (one direction only); the response echoes the requested
        dot_number.

        Args:
            dot_number: The carrier’s USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/custom-data"),
            path_params=[param[str]("dot_number", dot_number)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CustomDataCarrierResponse],
            error_mapper=get_carrier_custom_data_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_equipment_for_sale(
        self,
        dot_number: str,
        *,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EquipmentForSaleResponse, GetCarrierEquipmentForSaleErrorBody]:
        """Cross-references the VINs this carrier has been inspected with against a marketplace dataset of trucks and
        trailers currently (or recently) listed for sale. Returns one row per matching VIN, sorted by most recent
        inspection date. Empty results are common.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 25, max: 200)
            page: Page number (default: 1)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/equipment-for-sale"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("page", page)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EquipmentForSaleResponse],
            error_mapper=get_carrier_equipment_for_sale_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_inspections(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InspectionsResponse, GetCarrierInspectionsErrorBody]:
        """Returns roadside inspection history with metadata and out-of-service counts. Use
        /v1/inspections/{inspection_id}/violations to get violation details for a specific inspection.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/inspections"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[InspectionsResponse],
            error_mapper=get_carrier_inspections_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_insurance(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InsuranceResponse, GetCarrierInsuranceErrorBody]:
        """Retrieve insurance filings (BIPD, cargo, bond) for a carrier from the FMCSA insurance table. Includes policy
        numbers, coverage limits, and insurer details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code (e.g. BIPD, CARGO, BOND)
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            date_from: Effective date start (ISO date)
            date_to: Effective date end (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/insurance"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortOrderVariantMzkjsfOrStr | None]("sort_order", sort_order),
                param[str | None]("insurance_type", insurance_type),
                param[str | None]("insurer", insurer),
                param[int | None]("min_coverage", min_coverage),
                param[Date | None]("date_from", date_from),
                param[Date | None]("date_to", date_to),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[InsuranceResponse],
            error_mapper=get_carrier_insurance_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_insurance_by_mc(
        self,
        mc_number: str,
        *,
        limit: int | None = 50,
        page: int | None = 1,
        sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE,
        sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC,
        insurance_type: str | None = None,
        insurer: str | None = None,
        min_coverage: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InsuranceResponse, GetCarrierInsuranceByMcErrorBody]:
        """Retrieve insurance filings by MC docket number. Same response shape and filters as the DOT-based insurance
        endpoint.

        Args:
            mc_number: MC docket number (numeric)
            limit: Results per page (default: 50, max: 500)
            page: Page number (default: 1)
            sort_by: Sort field
            sort_order: Sort direction
            insurance_type: Filter by insurance type code
            insurer: Partial match on insurance company name
            min_coverage: Minimum BIPD dollar limit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/mc/{mc_number}/insurance"),
            path_params=[param[str]("mc_number", mc_number)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("page", page),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortOrderVariantMzkjsfOrStr | None]("sort_order", sort_order),
                param[str | None]("insurance_type", insurance_type),
                param[str | None]("insurer", insurer),
                param[int | None]("min_coverage", min_coverage),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[InsuranceResponse],
            error_mapper=get_carrier_insurance_by_mc_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_mc_sales(
        self, dot_number: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[McSalesResponse, GetCarrierMcSalesErrorBody]:
        """Returns any authority-for-sale listings (Facebook groups, Telegram channels, BizBuySell, etc.) linked to this
        carrier's DOT number, with seller info, asking prices, post URLs, and matching reasoning. Returns found: false
        with mc_sale: null when no listings are linked.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/mc-sales"),
            path_params=[param[int]("dot_number", dot_number)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[McSalesResponse],
            error_mapper=get_carrier_mc_sales_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_news(
        self,
        dot_number: str,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NewsResponse, GetCarrierNewsErrorBody]:
        """Returns recent news articles and press mentions related to the carrier.

        Args:
            dot_number: The carrier's USDOT number
            start_date: Filter from date (ISO 8601)
            end_date: Filter to date (ISO 8601)
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/news"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[NewsResponse],
            error_mapper=get_carrier_news_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_overview(
        self, dot_number: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[OverviewResponse, GetCarrierOverviewErrorBody]:
        """Returns an AI-generated summary overview of a carrier including key highlights.

        Args:
            dot_number: The carrier's USDOT number
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/overview"),
            path_params=[param[str]("dot_number", dot_number)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[OverviewResponse],
            error_mapper=get_carrier_overview_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_risk_signals(
        self,
        dot_number: str,
        *,
        force_refresh: bool | None = False,
        include_equipment: bool | None = True,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RiskSignalsResponse, GetCarrierRiskSignalsErrorBody]:
        """Aggregated carrier risk assessment in a single call. Returns an AI-generated risk score (0-10) and level,
        plus six signal categories — authority-for-sale listings, equipment-for-sale marketplace matches,
        financial-distress indicators, fraud/chameleon patterns, historical authority/insurance/change-event patterns,
        and recent news sentiment. Each category carries a derived level of "high", "medium", "clear", or "unknown". The
        risk summary is cached; pass force_refresh=true to force regeneration.

        Args:
            dot_number: The carrier's USDOT number
            force_refresh: Set to true to bypass the cached risk summary and regenerate it from current signals
                (slower).
            include_equipment: Set to false to skip the equipment-marketplace VIN lookup for a faster response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/risk-signals"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[bool | None]("force_refresh", force_refresh),
                param[bool | None]("include_equipment", include_equipment),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RiskSignalsResponse],
            error_mapper=get_carrier_risk_signals_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_safety_benchmark(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        include: str | None = None,
        peer_key: str | None = None,
        violations_limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SafetyBenchmarkResponse, GetCarrierSafetyBenchmarkErrorBody]:
        """A carrier’s safety standing: a FIXED overall score and letter grade (computed once against the canonical peer
        model — it never changes with the lens) plus a peer comparison re-framed against whichever peer_group you pick.
        Percentiles are always oriented so 100 is best. Check peer_group.reliable before presenting comparisons; thin
        buckets (n < 384) are returned flagged, never hidden. Data refreshes weekly (as_of). 404 no_benchmark means the
        carrier has no inspection history, not an invalid DOT.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            include: Comma-separated subset of: overall, categories, metrics, violations, flags (default: all five)
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            violations_limit: Max inline violation rows; page the /violations sub-resource for the full list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/safety-benchmark"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[str | None]("peer_group", peer_group),
                param[str | None]("include", include),
                param[str | None]("peer_key", peer_key),
                param[int | None]("violations_limit", violations_limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SafetyBenchmarkResponse],
            error_mapper=get_carrier_safety_benchmark_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_safety_benchmark_violations(
        self,
        dot_number: str,
        *,
        peer_group: str | None = "industry",
        peer_key: str | None = None,
        limit: int | None = 25,
        page: int | None = 1,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SafetyBenchmarkViolationsPage, GetCarrierSafetyBenchmarkViolationsErrorBody]:
        """The violations section of the safety benchmark on its own, paginated. Same peer framing and row shape as the
        parent endpoint, sorted worst over-index first.

        Args:
            dot_number: The carrier’s USDOT number
            peer_group: Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return
                400.
            peer_key: Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks | Local") instead of the
                carrier’s own
            limit: Value sent with the request.
            page: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/safety-benchmark/violations"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[str | None]("peer_group", peer_group),
                param[str | None]("peer_key", peer_key),
                param[int | None]("limit", limit),
                param[int | None]("page", page),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SafetyBenchmarkViolationsPage],
            error_mapper=get_carrier_safety_benchmark_violations_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_timeline(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        category: str | None = None,
        date_from: Date | None = None,
        date_to: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TimelineResponse, GetCarrierTimelineErrorBody]:
        """Merged chronological feed of carrier change events and authority history. Combines field-level changes from
        monthly FMCSA census diffs (contact, address, fleet, operations, authority, people) with authority history
        records.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            category: Comma-separated categories: contact, address, fleet, operations, authority, people
            date_from: Start date (ISO date)
            date_to: End date (ISO date)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/timeline"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[str | None]("category", category),
                param[Date | None]("date_from", date_from),
                param[Date | None]("date_to", date_to),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TimelineResponse],
            error_mapper=get_carrier_timeline_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_trailers(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrailersResponse, GetCarrierTrailersErrorBody]:
        """Returns the carrier's registered trailer fleet. Includes VIN, manufacturer, type, and reefer status.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/trailers"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TrailersResponse],
            error_mapper=get_carrier_trailers_error_mapper,
            request_options=request_options,
        )

    async def get_carrier_trucks(
        self,
        dot_number: str,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrucksResponse, GetCarrierTrucksErrorBody]:
        """Returns the carrier's registered truck fleet. Includes VIN, make, model, engine specs, weight, and
        manufacturing details.

        Args:
            dot_number: The carrier's USDOT number
            limit: Results per page (default: 50, max: 200)
            offset: Number of results to skip (default: 0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/trucks"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TrucksResponse],
            error_mapper=get_carrier_trucks_error_mapper,
            request_options=request_options,
        )

    async def get_similar_carriers(
        self, dot_number: str, *, limit: int | None = 20, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SimilarResponse, GetSimilarCarriersErrorBody]:
        """Find carriers similar to the specified carrier based on fleet size, location, cargo type, and other
        attributes.

        Args:
            dot_number: The carrier's USDOT number
            limit: Max results (default: 20, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/{dot_number}/similar"),
            path_params=[param[str]("dot_number", dot_number)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SimilarResponse],
            error_mapper=get_similar_carriers_error_mapper,
            request_options=request_options,
        )

    async def query_carriers(
        self,
        body: CarrierQueryRequest | CarrierQueryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CarrierQueryResponse, QueryCarriersErrorBody]:
        """Filtered search with include/exclude conditions, geo-radius search, sorting, and field projection. No company
        name required — filter by state, fleet size, cargo type, technology, authority status, revenue, and more.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/carriers/query"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CarrierQueryRequest | CarrierQueryRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CarrierQueryResponse],
            error_mapper=query_carriers_error_mapper,
            request_options=request_options,
        )

    async def search_carriers(
        self,
        company_name: str,
        *,
        domain: str | None = None,
        state: str | None = None,
        city: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CarrierSearchResponse, SearchCarriersErrorBody]:
        """Match a company to a carrier by name, domain, state, and city. Returns ranked results with a confidence
        score. At minimum, company_name is required.

        Args:
            company_name: Company name to match against (fuzzy matching)
            domain: Company website domain (e.g. "swifttrans.com") — improves match accuracy
            state: State abbreviation (e.g. "TX", "CA")
            city: City name (e.g. "Phoenix", "Dallas")
            page: Page number (default: 1)
            limit: Results per page (default: 10, max: 50)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/carriers/search"),
            query_params=[
                param[str]("company_name", company_name),
                param[str | None]("domain", domain),
                param[str | None]("state", state),
                param[str | None]("city", city),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CarrierSearchResponse],
            error_mapper=search_carriers_error_mapper,
            request_options=request_options,
        )
