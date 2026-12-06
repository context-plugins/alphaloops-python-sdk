<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomData — operations

Accessor: `client.custom_data` · Source: `alphaloops/apis/custom_data.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_data.get_custom_data_fields

- **Route**: `GET /v1/custom-data/fields`
- **Auth**: `bearer_auth`
- **Signature**: `def get_custom_data_fields(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CustomDataFieldsResponse`
- **Returns (raw)**: `ApiResult[CustomDataFieldsResponse, GetCustomDataFieldsErrorBody]`
- **Error**: `GetCustomDataFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataFieldsResponse` | `alphaloops/models/custom_data_fields_response.py` |
| `GetCustomDataFieldsErrorBody` | `alphaloops/errors/get_custom_data_fields_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.custom_data.list_custom_data

- **Route**: `GET /v1/custom-data`
- **Auth**: `bearer_auth`
- **Signature**: `def list_custom_data(*, limit: int | None = 100, page: int | None = 1, cursor: str | None = None, dot_number: str | None = None, updated_after: RFC3339DateTime | None = None, updated_before: RFC3339DateTime | None = None, sort_by: SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None = SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `page` — query · `cursor` — query · `dot_number` — query · `updated_after` — query · `updated_before` — query · `sort_by` — query · `sort_order` — query
- **Returns (parsed)**: `CustomDataCollectionResponse`
- **Returns (raw)**: `ApiResult[CustomDataCollectionResponse, ListCustomDataErrorBody]`
- **Error**: `ListCustomDataErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr` | `alphaloops/models/enums/sort_by_alpha_loops_fmcsa_carrier_data_custom_data_api.py` |
| `SortOrderOrStr` | `alphaloops/models/enums/sort_order.py` |
| `CustomDataCollectionResponse` | `alphaloops/models/custom_data_collection_response.py` |
| `ListCustomDataErrorBody` | `alphaloops/errors/list_custom_data_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.custom_data.lookup_custom_data

- **Route**: `POST /v1/custom-data/lookup`
- **Auth**: `bearer_auth`
- **Signature**: `def lookup_custom_data(body: CustomDataLookupRequest | CustomDataLookupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CustomDataLookupResponse`
- **Returns (raw)**: `ApiResult[CustomDataLookupResponse, LookupCustomDataErrorBody]`
- **Error**: `LookupCustomDataErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataLookupRequest` | `alphaloops/models/custom_data_lookup_request.py` |
| `CustomDataLookupRequestDict` | `alphaloops/models/custom_data_lookup_request.py` |
| `CustomDataLookupResponse` | `alphaloops/models/custom_data_lookup_response.py` |
| `LookupCustomDataErrorBody` | `alphaloops/errors/lookup_custom_data_error.py` |
| `Error` | `alphaloops/models/error.py` |

