from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.carriers import AsyncCarriers
from .apis.contacts import AsyncContacts
from .apis.custom_data import AsyncCustomData
from .apis.inspections import AsyncInspections
from .apis.mc_sale_listings import AsyncMcSaleListings
from .apis.mc_sales import AsyncMcSales
from .apis.peer_groups import AsyncPeerGroups
from .apis.vins import AsyncVins
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAlphaloopsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAlphaloopsClient(BaseAlphaloopsClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AlphaloopsClient/1.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("ALPHALOOPS_BEARER_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def carriers(self) -> AsyncCarriers:
        return AsyncCarriers(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> AsyncContacts:
        return AsyncContacts(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data(self) -> AsyncCustomData:
        return AsyncCustomData(self._raw_client, self._server, self._auth)

    @cached_property
    def inspections(self) -> AsyncInspections:
        return AsyncInspections(self._raw_client, self._server, self._auth)

    @cached_property
    def mc_sale_listings(self) -> AsyncMcSaleListings:
        return AsyncMcSaleListings(self._raw_client, self._server, self._auth)

    @cached_property
    def mc_sales(self) -> AsyncMcSales:
        return AsyncMcSales(self._raw_client, self._server, self._auth)

    @cached_property
    def peer_groups(self) -> AsyncPeerGroups:
        return AsyncPeerGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def vins(self) -> AsyncVins:
        return AsyncVins(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAlphaloopsClient
