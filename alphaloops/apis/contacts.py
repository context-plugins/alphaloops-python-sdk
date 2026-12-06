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
from ..errors.enrich_contact_error import EnrichContactErrorBody, enrich_contact_error_mapper
from ..errors.search_contacts_error import SearchContactsErrorBody, search_contacts_error_mapper
from ..models.contact_search_response import ContactSearchResponse
from ..models.enriched_contact import EnrichedContact
from ..models.enums.job_title_levels import JobTitleLevelsOrStr
from ..server.server import Server


class Contacts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactsWithRawResponse(client, server, auth)

    def enrich_contact(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EnrichedContact:
        """Returns verified emails, phone numbers, skills, full work history, education, and social profiles. Consumes 1
        enrichment credit per new lookup (cached results are free). Returns HTTP 402 when credits are exhausted.

        Args:
            contact_id: The contact ID returned from /v1/contacts/search
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Enriched contact profile

        Raises:
            ApiError: Invalid or missing API key Enrichment credits exhausted Carrier does not exist Too many requests.
                Check X-RateLimit-Remaining and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.enrich_contact(contact_id, request_options=request_options))

    def search_contacts(
        self,
        *,
        dot_number: str | None = None,
        company_name: str | None = None,
        job_title: str | None = None,
        job_title_levels: JobTitleLevelsOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactSearchResponse:
        """Returns professional profiles including name, title, seniority, social profiles, and industry. Use dot_number
        or company_name to search. Note: This endpoint may return HTTP 202 with a Retry-After header if contacts are
        still being fetched — retry after the specified delay.

        Args:
            dot_number: The carrier's USDOT number
            company_name: Company name to search (required if dot_number not provided)
            job_title: Filter by job title keyword (e.g. "safety", "operations")
            job_title_levels: Filter by seniority level
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated contact results

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.search_contacts(
                dot_number=dot_number,
                company_name=company_name,
                job_title=job_title,
                job_title_levels=job_title_levels,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ContactsWithRawResponse:
        return self._with_raw_response


class AsyncContacts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactsWithRawResponse(client, server, auth)

    async def enrich_contact(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EnrichedContact:
        """Returns verified emails, phone numbers, skills, full work history, education, and social profiles. Consumes 1
        enrichment credit per new lookup (cached results are free). Returns HTTP 402 when credits are exhausted.

        Args:
            contact_id: The contact ID returned from /v1/contacts/search
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Enriched contact profile

        Raises:
            ApiError: Invalid or missing API key Enrichment credits exhausted Carrier does not exist Too many requests.
                Check X-RateLimit-Remaining and Retry-After headers. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.enrich_contact(contact_id, request_options=request_options))

    async def search_contacts(
        self,
        *,
        dot_number: str | None = None,
        company_name: str | None = None,
        job_title: str | None = None,
        job_title_levels: JobTitleLevelsOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactSearchResponse:
        """Returns professional profiles including name, title, seniority, social profiles, and industry. Use dot_number
        or company_name to search. Note: This endpoint may return HTTP 202 with a Retry-After header if contacts are
        still being fetched — retry after the specified delay.

        Args:
            dot_number: The carrier's USDOT number
            company_name: Company name to search (required if dot_number not provided)
            job_title: Filter by job title keyword (e.g. "safety", "operations")
            job_title_levels: Filter by seniority level
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated contact results

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.search_contacts(
                dot_number=dot_number,
                company_name=company_name,
                job_title=job_title,
                job_title_levels=job_title_levels,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactsWithRawResponse:
        return self._with_raw_response


class ContactsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def enrich_contact(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EnrichedContact, EnrichContactErrorBody]:
        """Returns verified emails, phone numbers, skills, full work history, education, and social profiles. Consumes 1
        enrichment credit per new lookup (cached results are free). Returns HTTP 402 when credits are exhausted.

        Args:
            contact_id: The contact ID returned from /v1/contacts/search
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/contacts/{contact_id}/enrich"),
            path_params=[param[str]("contact_id", contact_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EnrichedContact],
            error_mapper=enrich_contact_error_mapper,
            request_options=request_options,
        )

    def search_contacts(
        self,
        *,
        dot_number: str | None = None,
        company_name: str | None = None,
        job_title: str | None = None,
        job_title_levels: JobTitleLevelsOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactSearchResponse, SearchContactsErrorBody]:
        """Returns professional profiles including name, title, seniority, social profiles, and industry. Use dot_number
        or company_name to search. Note: This endpoint may return HTTP 202 with a Retry-After header if contacts are
        still being fetched — retry after the specified delay.

        Args:
            dot_number: The carrier's USDOT number
            company_name: Company name to search (required if dot_number not provided)
            job_title: Filter by job title keyword (e.g. "safety", "operations")
            job_title_levels: Filter by seniority level
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/contacts/search"),
            query_params=[
                param[str | None]("dot_number", dot_number),
                param[str | None]("company_name", company_name),
                param[str | None]("job_title", job_title),
                param[JobTitleLevelsOrStr | None]("job_title_levels", job_title_levels),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ContactSearchResponse],
            error_mapper=search_contacts_error_mapper,
            request_options=request_options,
        )


class AsyncContactsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def enrich_contact(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EnrichedContact, EnrichContactErrorBody]:
        """Returns verified emails, phone numbers, skills, full work history, education, and social profiles. Consumes 1
        enrichment credit per new lookup (cached results are free). Returns HTTP 402 when credits are exhausted.

        Args:
            contact_id: The contact ID returned from /v1/contacts/search
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/contacts/{contact_id}/enrich"),
            path_params=[param[str]("contact_id", contact_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EnrichedContact],
            error_mapper=enrich_contact_error_mapper,
            request_options=request_options,
        )

    async def search_contacts(
        self,
        *,
        dot_number: str | None = None,
        company_name: str | None = None,
        job_title: str | None = None,
        job_title_levels: JobTitleLevelsOrStr | None = None,
        page: int | None = 1,
        limit: int | None = 25,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactSearchResponse, SearchContactsErrorBody]:
        """Returns professional profiles including name, title, seniority, social profiles, and industry. Use dot_number
        or company_name to search. Note: This endpoint may return HTTP 202 with a Retry-After header if contacts are
        still being fetched — retry after the specified delay.

        Args:
            dot_number: The carrier's USDOT number
            company_name: Company name to search (required if dot_number not provided)
            job_title: Filter by job title keyword (e.g. "safety", "operations")
            job_title_levels: Filter by seniority level
            page: Page number (default: 1)
            limit: Results per page (default: 25, max: 100)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/contacts/search"),
            query_params=[
                param[str | None]("dot_number", dot_number),
                param[str | None]("company_name", company_name),
                param[str | None]("job_title", job_title),
                param[JobTitleLevelsOrStr | None]("job_title_levels", job_title_levels),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ContactSearchResponse],
            error_mapper=search_contacts_error_mapper,
            request_options=request_options,
        )
