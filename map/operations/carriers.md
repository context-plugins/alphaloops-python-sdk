<!-- Generated file — do not edit; regenerated with the SDK. -->

# Carriers — operations

Accessor: `client.carriers` · Source: `alphaloops/apis/carriers.py` · 22 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.carriers.get_carrier_authority

- **Route**: `GET /v1/carriers/{dot_number}/authority`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_authority(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AuthorityResponse`
- **Returns (raw)**: `ApiResult[AuthorityResponse, GetCarrierAuthorityErrorBody]`
- **Error**: `GetCarrierAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorityResponse` | `alphaloops/models/authority_response.py` |
| `GetCarrierAuthorityErrorBody` | `alphaloops/errors/get_carrier_authority_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_by_dot

- **Route**: `GET /v1/carriers/{dot_number}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_by_dot(dot_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `fields` — query
- **Returns (parsed)**: `CarrierProfile`
- **Returns (raw)**: `ApiResult[CarrierProfile, GetCarrierByDotErrorBody]`
- **Error**: `GetCarrierByDotErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CarrierProfile` | `alphaloops/models/carrier_profile.py` |
| `GetCarrierByDotErrorBody` | `alphaloops/errors/get_carrier_by_dot_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_by_mc

- **Route**: `GET /v1/carriers/mc/{mc_number}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_by_mc(mc_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mc_number`
- **Params**: `mc_number` — path · `fields` — query
- **Returns (parsed)**: `CarrierProfile`
- **Returns (raw)**: `ApiResult[CarrierProfile, GetCarrierByMcErrorBody]`
- **Error**: `GetCarrierByMcErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CarrierProfile` | `alphaloops/models/carrier_profile.py` |
| `GetCarrierByMcErrorBody` | `alphaloops/errors/get_carrier_by_mc_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_connections

- **Route**: `GET /v1/carriers/{dot_number}/connections`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_connections(dot_number: str, *, limit: int | None = 50, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query
- **Returns (parsed)**: `ConnectionsResponse`
- **Returns (raw)**: `ApiResult[ConnectionsResponse, GetCarrierConnectionsErrorBody]`
- **Error**: `GetCarrierConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectionsResponse` | `alphaloops/models/connections_response.py` |
| `GetCarrierConnectionsErrorBody` | `alphaloops/errors/get_carrier_connections_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_crashes

- **Route**: `GET /v1/carriers/{dot_number}/crashes`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_crashes(dot_number: str, *, start_date: Date | None = None, end_date: Date | None = None, severity: SeverityFatalOrStr | None = None, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `start_date` — query · `end_date` — query · `severity` — query · `page` — query · `limit` — query
- **Returns (parsed)**: `CrashesResponse`
- **Returns (raw)**: `ApiResult[CrashesResponse, GetCarrierCrashesErrorBody]`
- **Error**: `GetCarrierCrashesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SeverityFatalOrStr` | `alphaloops/models/enums/severity_fatal.py` |
| `CrashesResponse` | `alphaloops/models/crashes_response.py` |
| `GetCarrierCrashesErrorBody` | `alphaloops/errors/get_carrier_crashes_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_custom_data

- **Route**: `GET /v1/carriers/{dot_number}/custom-data`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_custom_data(dot_number: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path
- **Returns (parsed)**: `CustomDataCarrierResponse`
- **Returns (raw)**: `ApiResult[CustomDataCarrierResponse, GetCarrierCustomDataErrorBody]`
- **Error**: `GetCarrierCustomDataErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDataCarrierResponse` | `alphaloops/models/custom_data_carrier_response.py` |
| `GetCarrierCustomDataErrorBody` | `alphaloops/errors/get_carrier_custom_data_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_equipment_for_sale

- **Route**: `GET /v1/carriers/{dot_number}/equipment-for-sale`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_equipment_for_sale(dot_number: str, *, limit: int | None = 25, page: int | None = 1, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `page` — query
- **Returns (parsed)**: `EquipmentForSaleResponse`
- **Returns (raw)**: `ApiResult[EquipmentForSaleResponse, GetCarrierEquipmentForSaleErrorBody]`
- **Error**: `GetCarrierEquipmentForSaleErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EquipmentForSaleResponse` | `alphaloops/models/equipment_for_sale_response.py` |
| `GetCarrierEquipmentForSaleErrorBody` | `alphaloops/errors/get_carrier_equipment_for_sale_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_inspections

- **Route**: `GET /v1/carriers/{dot_number}/inspections`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_inspections(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `InspectionsResponse`
- **Returns (raw)**: `ApiResult[InspectionsResponse, GetCarrierInspectionsErrorBody]`
- **Error**: `GetCarrierInspectionsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InspectionsResponse` | `alphaloops/models/inspections_response.py` |
| `GetCarrierInspectionsErrorBody` | `alphaloops/errors/get_carrier_inspections_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_insurance

- **Route**: `GET /v1/carriers/{dot_number}/insurance`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_insurance(dot_number: str, *, limit: int | None = 50, page: int | None = 1, sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE, sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC, insurance_type: str | None = None, insurer: str | None = None, min_coverage: int | None = None, date_from: Date | None = None, date_to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `page` — query · `sort_by` — query · `sort_order` — query · `insurance_type` — query · `insurer` — query · `min_coverage` — query · `date_from` — query · `date_to` — query
- **Returns (parsed)**: `InsuranceResponse`
- **Returns (raw)**: `ApiResult[InsuranceResponse, GetCarrierInsuranceErrorBody]`
- **Error**: `GetCarrierInsuranceErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `alphaloops/models/enums/sort_by.py` |
| `SortOrderVariantMzkjsfOrStr` | `alphaloops/models/enums/sort_order_variant_mzkjsf.py` |
| `InsuranceResponse` | `alphaloops/models/insurance_response.py` |
| `GetCarrierInsuranceErrorBody` | `alphaloops/errors/get_carrier_insurance_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_insurance_by_mc

- **Route**: `GET /v1/carriers/mc/{mc_number}/insurance`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_insurance_by_mc(mc_number: str, *, limit: int | None = 50, page: int | None = 1, sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE, sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC, insurance_type: str | None = None, insurer: str | None = None, min_coverage: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mc_number`
- **Params**: `mc_number` — path · `limit` — query · `page` — query · `sort_by` — query · `sort_order` — query · `insurance_type` — query · `insurer` — query · `min_coverage` — query
- **Returns (parsed)**: `InsuranceResponse`
- **Returns (raw)**: `ApiResult[InsuranceResponse, GetCarrierInsuranceByMcErrorBody]`
- **Error**: `GetCarrierInsuranceByMcErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `alphaloops/models/enums/sort_by.py` |
| `SortOrderVariantMzkjsfOrStr` | `alphaloops/models/enums/sort_order_variant_mzkjsf.py` |
| `InsuranceResponse` | `alphaloops/models/insurance_response.py` |
| `GetCarrierInsuranceByMcErrorBody` | `alphaloops/errors/get_carrier_insurance_by_mc_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_mc_sales

- **Route**: `GET /v1/carriers/{dot_number}/mc-sales`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_mc_sales(dot_number: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path
- **Returns (parsed)**: `McSalesResponse`
- **Returns (raw)**: `ApiResult[McSalesResponse, GetCarrierMcSalesErrorBody]`
- **Error**: `GetCarrierMcSalesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `McSalesResponse` | `alphaloops/models/mc_sales_response.py` |
| `GetCarrierMcSalesErrorBody` | `alphaloops/errors/get_carrier_mc_sales_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_news

- **Route**: `GET /v1/carriers/{dot_number}/news`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_news(dot_number: str, *, start_date: Date | None = None, end_date: Date | None = None, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `start_date` — query · `end_date` — query · `page` — query · `limit` — query
- **Returns (parsed)**: `NewsResponse`
- **Returns (raw)**: `ApiResult[NewsResponse, GetCarrierNewsErrorBody]`
- **Error**: `GetCarrierNewsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NewsResponse` | `alphaloops/models/news_response.py` |
| `GetCarrierNewsErrorBody` | `alphaloops/errors/get_carrier_news_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_overview

- **Route**: `GET /v1/carriers/{dot_number}/overview`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_overview(dot_number: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path
- **Returns (parsed)**: `OverviewResponse`
- **Returns (raw)**: `ApiResult[OverviewResponse, GetCarrierOverviewErrorBody]`
- **Error**: `GetCarrierOverviewErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OverviewResponse` | `alphaloops/models/overview_response.py` |
| `GetCarrierOverviewErrorBody` | `alphaloops/errors/get_carrier_overview_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_risk_signals

- **Route**: `GET /v1/carriers/{dot_number}/risk-signals`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_risk_signals(dot_number: str, *, force_refresh: bool | None = False, include_equipment: bool | None = True, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `force_refresh` — query · `include_equipment` — query
- **Returns (parsed)**: `RiskSignalsResponse`
- **Returns (raw)**: `ApiResult[RiskSignalsResponse, GetCarrierRiskSignalsErrorBody]`
- **Error**: `GetCarrierRiskSignalsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RiskSignalsResponse` | `alphaloops/models/risk_signals_response.py` |
| `GetCarrierRiskSignalsErrorBody` | `alphaloops/errors/get_carrier_risk_signals_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_safety_benchmark

- **Route**: `GET /v1/carriers/{dot_number}/safety-benchmark`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_safety_benchmark(dot_number: str, *, peer_group: str | None = "industry", include: str | None = None, peer_key: str | None = None, violations_limit: int | None = 25, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `peer_group` — query · `include` — query · `peer_key` — query · `violations_limit` — query
- **Returns (parsed)**: `SafetyBenchmarkResponse`
- **Returns (raw)**: `ApiResult[SafetyBenchmarkResponse, GetCarrierSafetyBenchmarkErrorBody]`
- **Error**: `GetCarrierSafetyBenchmarkErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SafetyBenchmarkResponse` | `alphaloops/models/safety_benchmark_response.py` |
| `GetCarrierSafetyBenchmarkErrorBody` | `alphaloops/errors/get_carrier_safety_benchmark_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_safety_benchmark_violations

- **Route**: `GET /v1/carriers/{dot_number}/safety-benchmark/violations`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_safety_benchmark_violations(dot_number: str, *, peer_group: str | None = "industry", peer_key: str | None = None, limit: int | None = 25, page: int | None = 1, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `peer_group` — query · `peer_key` — query · `limit` — query · `page` — query
- **Returns (parsed)**: `SafetyBenchmarkViolationsPage`
- **Returns (raw)**: `ApiResult[SafetyBenchmarkViolationsPage, GetCarrierSafetyBenchmarkViolationsErrorBody]`
- **Error**: `GetCarrierSafetyBenchmarkViolationsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SafetyBenchmarkViolationsPage` | `alphaloops/models/safety_benchmark_violations_page.py` |
| `GetCarrierSafetyBenchmarkViolationsErrorBody` | `alphaloops/errors/get_carrier_safety_benchmark_violations_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_timeline

- **Route**: `GET /v1/carriers/{dot_number}/timeline`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_timeline(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, category: str | None = None, date_from: Date | None = None, date_to: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `offset` — query · `category` — query · `date_from` — query · `date_to` — query
- **Returns (parsed)**: `TimelineResponse`
- **Returns (raw)**: `ApiResult[TimelineResponse, GetCarrierTimelineErrorBody]`
- **Error**: `GetCarrierTimelineErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimelineResponse` | `alphaloops/models/timeline_response.py` |
| `GetCarrierTimelineErrorBody` | `alphaloops/errors/get_carrier_timeline_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_trailers

- **Route**: `GET /v1/carriers/{dot_number}/trailers`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_trailers(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `TrailersResponse`
- **Returns (raw)**: `ApiResult[TrailersResponse, GetCarrierTrailersErrorBody]`
- **Error**: `GetCarrierTrailersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrailersResponse` | `alphaloops/models/trailers_response.py` |
| `GetCarrierTrailersErrorBody` | `alphaloops/errors/get_carrier_trailers_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_carrier_trucks

- **Route**: `GET /v1/carriers/{dot_number}/trucks`
- **Auth**: `bearer_auth`
- **Signature**: `def get_carrier_trucks(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `TrucksResponse`
- **Returns (raw)**: `ApiResult[TrucksResponse, GetCarrierTrucksErrorBody]`
- **Error**: `GetCarrierTrucksErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrucksResponse` | `alphaloops/models/trucks_response.py` |
| `GetCarrierTrucksErrorBody` | `alphaloops/errors/get_carrier_trucks_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.get_similar_carriers

- **Route**: `GET /v1/carriers/{dot_number}/similar`
- **Auth**: `bearer_auth`
- **Signature**: `def get_similar_carriers(dot_number: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dot_number`
- **Params**: `dot_number` — path · `limit` — query
- **Returns (parsed)**: `SimilarResponse`
- **Returns (raw)**: `ApiResult[SimilarResponse, GetSimilarCarriersErrorBody]`
- **Error**: `GetSimilarCarriersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SimilarResponse` | `alphaloops/models/similar_response.py` |
| `GetSimilarCarriersErrorBody` | `alphaloops/errors/get_similar_carriers_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.query_carriers

- **Route**: `POST /v1/carriers/query`
- **Auth**: `bearer_auth`
- **Signature**: `def query_carriers(body: CarrierQueryRequest | CarrierQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CarrierQueryResponse`
- **Returns (raw)**: `ApiResult[CarrierQueryResponse, QueryCarriersErrorBody]`
- **Error**: `QueryCarriersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CarrierQueryRequest` | `alphaloops/models/carrier_query_request.py` |
| `CarrierQueryRequestDict` | `alphaloops/models/carrier_query_request.py` |
| `CarrierQueryResponse` | `alphaloops/models/carrier_query_response.py` |
| `QueryCarriersErrorBody` | `alphaloops/errors/query_carriers_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.carriers.search_carriers

- **Route**: `GET /v1/carriers/search`
- **Auth**: `bearer_auth`
- **Signature**: `def search_carriers(company_name: str, *, domain: str | None = None, state: str | None = None, city: str | None = None, page: int | None = 1, limit: int | None = 10, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_name`
- **Params**: `company_name` — query · `domain` — query · `state` — query · `city` — query · `page` — query · `limit` — query
- **Returns (parsed)**: `CarrierSearchResponse`
- **Returns (raw)**: `ApiResult[CarrierSearchResponse, SearchCarriersErrorBody]`
- **Error**: `SearchCarriersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CarrierSearchResponse` | `alphaloops/models/carrier_search_response.py` |
| `SearchCarriersErrorBody` | `alphaloops/errors/search_carriers_error.py` |
| `Error` | `alphaloops/models/error.py` |

