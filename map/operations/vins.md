<!-- Generated file — do not edit; regenerated with the SDK. -->

# Vins — operations

Accessor: `client.vins` · Source: `alphaloops/apis/vins.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vins.lookup_vins

- **Route**: `GET /v1/vins`
- **Auth**: `bearer_auth`
- **Signature**: `def lookup_vins(*, vin: str | None = None, vins: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `vin` — query · `vins` — query
- **Returns (parsed)**: `VinsResponse`
- **Returns (raw)**: `ApiResult[VinsResponse, LookupVinsErrorBody]`
- **Error**: `LookupVinsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VinsResponse` | `alphaloops/models/vins_response.py` |
| `LookupVinsErrorBody` | `alphaloops/errors/lookup_vins_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.vins.lookup_vins_batch

- **Route**: `POST /v1/vins`
- **Auth**: `bearer_auth`
- **Signature**: `def lookup_vins_batch(body: V1VinsRequest | V1VinsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `VinsResponse`
- **Returns (raw)**: `ApiResult[VinsResponse, LookupVinsBatchErrorBody]`
- **Error**: `LookupVinsBatchErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1VinsRequest` | `alphaloops/models/v1_vins_request.py` |
| `V1VinsRequestDict` | `alphaloops/models/v1_vins_request.py` |
| `VinsResponse` | `alphaloops/models/vins_response.py` |
| `LookupVinsBatchErrorBody` | `alphaloops/errors/lookup_vins_batch_error.py` |
| `Error` | `alphaloops/models/error.py` |

