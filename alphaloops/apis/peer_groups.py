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
    unwrap,
)
from ..errors.list_peer_groups_error import ListPeerGroupsErrorBody, list_peer_groups_error_mapper
from ..models.peer_groups_response import PeerGroupsResponse
from ..server.server import Server


class PeerGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PeerGroupsWithRawResponse(client, server, auth)

    def list_peer_groups(self, *, request_options: RequestOptionsOrDict | None = None) -> PeerGroupsResponse:
        """The 33 peer framings accepted by the peer_group parameter: industry, 7 single axes, 21 axis pairs, and the 4
        canonical scoring groups the fixed grade is computed against. Static metadata — call once to build a lens
        picker.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All peer-group definitions plus the reliability threshold

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_peer_groups(request_options=request_options))

    @property
    def with_raw_response(self) -> PeerGroupsWithRawResponse:
        return self._with_raw_response


class AsyncPeerGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPeerGroupsWithRawResponse(client, server, auth)

    async def list_peer_groups(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> PeerGroupsResponse:
        """The 33 peer framings accepted by the peer_group parameter: industry, 7 single axes, 21 axis pairs, and the 4
        canonical scoring groups the fixed grade is computed against. Static metadata — call once to build a lens
        picker.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All peer-group definitions plus the reliability threshold

        Raises:
            ApiError: Invalid or missing API key Too many requests. Check X-RateLimit-Remaining and Retry-After headers.
                ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_peer_groups(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPeerGroupsWithRawResponse:
        return self._with_raw_response


class PeerGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_peer_groups(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PeerGroupsResponse, ListPeerGroupsErrorBody]:
        """The 33 peer framings accepted by the peer_group parameter: industry, 7 single axes, 21 axis pairs, and the 4
        canonical scoring groups the fixed grade is computed against. Static metadata — call once to build a lens
        picker.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/peer-groups"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PeerGroupsResponse],
            error_mapper=list_peer_groups_error_mapper,
            request_options=request_options,
        )


class AsyncPeerGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_peer_groups(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PeerGroupsResponse, ListPeerGroupsErrorBody]:
        """The 33 peer framings accepted by the peer_group parameter: industry, 7 single axes, 21 axis pairs, and the 4
        canonical scoring groups the fixed grade is computed against. Static metadata — call once to build a lens
        picker.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/peer-groups"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PeerGroupsResponse],
            error_mapper=list_peer_groups_error_mapper,
            request_options=request_options,
        )
