<!-- Generated file — do not edit; regenerated with the SDK. -->

# McSales — operations

Accessor: `client.mc_sales` · Source: `alphaloops/apis/mc_sales.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mc_sales.list_mc_sales

- **Route**: `GET /v1/mc-sales`
- **Auth**: `bearer_auth`
- **Signature**: `def list_mc_sales(*, limit: int | None = 25, page: int | None = 1, sort_by: SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None = SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT, sort_order: SortOrderOrStr | None = SortOrder.DESC, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, updated_after: RFC3339DateTime | None = None, updated_before: RFC3339DateTime | None = None, state: str | None = None, min_confidence: float | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `page` — query · `sort_by` — query · `sort_order` — query · `created_after` — query · `created_before` — query · `updated_after` — query · `updated_before` — query · `state` — query · `min_confidence` — query
- **Returns (parsed)**: `McSalesCollectionResponse`
- **Returns (raw)**: `ApiResult[McSalesCollectionResponse, ListMcSalesErrorBody]`
- **Error**: `ListMcSalesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr` | `alphaloops/models/enums/sort_by_alpha_loops_fmcsa_carrier_data_mc_sales_api.py` |
| `SortOrderOrStr` | `alphaloops/models/enums/sort_order.py` |
| `McSalesCollectionResponse` | `alphaloops/models/mc_sales_collection_response.py` |
| `ListMcSalesErrorBody` | `alphaloops/errors/list_mc_sales_error.py` |
| `Error` | `alphaloops/models/error.py` |

