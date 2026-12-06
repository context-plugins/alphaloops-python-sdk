<!-- Generated file — do not edit; regenerated with the SDK. -->

# Inspections — operations

Accessor: `client.inspections` · Source: `alphaloops/apis/inspections.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.inspections.get_inspection_violations

- **Route**: `GET /v1/inspections/{inspection_id}/violations`
- **Auth**: `bearer_auth`
- **Signature**: `def get_inspection_violations(inspection_id: str, *, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `inspection_id`
- **Params**: `inspection_id` — path · `page` — query · `limit` — query
- **Returns (parsed)**: `ViolationsResponse`
- **Returns (raw)**: `ApiResult[ViolationsResponse, GetInspectionViolationsErrorBody]`
- **Error**: `GetInspectionViolationsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViolationsResponse` | `alphaloops/models/violations_response.py` |
| `GetInspectionViolationsErrorBody` | `alphaloops/errors/get_inspection_violations_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.inspections.get_vin_inspection_history

- **Route**: `GET /v1/inspections/vin/{vin}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_vin_inspection_history(vin: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vin`
- **Params**: `vin` — path
- **Returns (parsed)**: `VinInspectionResponse`
- **Returns (raw)**: `ApiResult[VinInspectionResponse, GetVinInspectionHistoryErrorBody]`
- **Error**: `GetVinInspectionHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VinInspectionResponse` | `alphaloops/models/vin_inspection_response.py` |
| `GetVinInspectionHistoryErrorBody` | `alphaloops/errors/get_vin_inspection_history_error.py` |
| `Error` | `alphaloops/models/error.py` |

