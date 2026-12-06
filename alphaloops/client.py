from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.carriers import Carriers
from .apis.contacts import Contacts
from .apis.custom_data import CustomData
from .apis.inspections import Inspections
from .apis.mc_sale_listings import McSaleListings
from .apis.mc_sales import McSales
from .apis.peer_groups import PeerGroups
from .apis.vins import Vins
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAlphaloopsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AlphaloopsClient(BaseAlphaloopsClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
        )

    @cached_property
    def carriers(self) -> Carriers:
        return Carriers(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> Contacts:
        return Contacts(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_data(self) -> CustomData:
        return CustomData(self._raw_client, self._server, self._auth)

    @cached_property
    def inspections(self) -> Inspections:
        return Inspections(self._raw_client, self._server, self._auth)

    @cached_property
    def mc_sale_listings(self) -> McSaleListings:
        return McSaleListings(self._raw_client, self._server, self._auth)

    @cached_property
    def mc_sales(self) -> McSales:
        return McSales(self._raw_client, self._server, self._auth)

    @cached_property
    def peer_groups(self) -> PeerGroups:
        return PeerGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def vins(self) -> Vins:
        return Vins(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AlphaloopsClient
