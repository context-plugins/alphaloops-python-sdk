<!-- Generated file — do not edit; regenerated with the SDK. -->

# McSaleListings — operations

Accessor: `client.mc_sale_listings` · Source: `alphaloops/apis/mc_sale_listings.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mc_sale_listings.list_mc_sale_listings

- **Route**: `GET /v1/mc-sale-listings`
- **Auth**: `bearer_auth`
- **Signature**: `def list_mc_sale_listings(*, limit: int | None = 25, cursor: str | None = None, source: str | None = None, posted_after: RFC3339DateTime | None = None, posted_before: RFC3339DateTime | None = None, state: str | None = None, min_price: float | None = None, max_price: float | None = None, amazon_status: str | None = None, highway_setup: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `source` — query · `posted_after` — query · `posted_before` — query · `state` — query · `min_price` — query · `max_price` — query · `amazon_status` — query · `highway_setup` — query
- **Returns (parsed)**: `McSaleListingsFeedResponse`
- **Returns (raw)**: `ApiResult[McSaleListingsFeedResponse, ListMcSaleListingsErrorBody]`
- **Error**: `ListMcSaleListingsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `McSaleListingsFeedResponse` | `alphaloops/models/mc_sale_listings_feed_response.py` |
| `ListMcSaleListingsErrorBody` | `alphaloops/errors/list_mc_sale_listings_error.py` |
| `Error` | `alphaloops/models/error.py` |

