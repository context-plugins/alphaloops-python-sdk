# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AlphaloopsClient](alphaloops/client.py)

## Carriers

> Source: [Carriers](alphaloops/apis/carriers.py)

<details>
<summary><code>def get_carrier_authority(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuthorityResponse, GetCarrierAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all authority actions including grants, revocations, and reinstatements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_authority("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierAuthorityErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_authority("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 50)<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of results to skip (default: 0)<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[AuthorityResponse](alphaloops/models/authority_response.py), [GetCarrierAuthorityErrorBody](alphaloops/errors/get_carrier_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuthorityResponse](alphaloops/models/authority_response.py)</code> -- Authority history records

**On `Failure`**: `error` is <code>[GetCarrierAuthorityErrorBody](alphaloops/errors/get_carrier_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_by_dot(dot_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CarrierProfile, GetCarrierByDotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the full carrier profile with 200+ fields including identity, authority, safety, fleet, technology stack, and contacts. Use the fields parameter to project only the fields you need.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_by_dot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierProfile
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierByDotErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_by_dot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierProfile
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierByDotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>fields</code> | <code>str \| None</code> | Comma-separated list of fields to return (e.g. "legal_name,power_units,latitude,longitude"). Omit to return all fields.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CarrierProfile](alphaloops/models/carrier_profile.py), [GetCarrierByDotErrorBody](alphaloops/errors/get_carrier_by_dot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CarrierProfile](alphaloops/models/carrier_profile.py)</code> -- Full carrier profile

**On `Failure`**: `error` is <code>[GetCarrierByDotErrorBody](alphaloops/errors/get_carrier_by_dot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_by_mc(mc_number: str, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CarrierProfile, GetCarrierByMcErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the full carrier profile (same fields as the DOT lookup). Supports the same ?fields= projection parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_by_mc("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierProfile
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierByMcErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_by_mc("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierProfile
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierByMcErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mc_number</code> | <code>str</code> | The carrier's MC or MX docket number |
| <code>fields</code> | <code>str \| None</code> | Comma-separated list of fields to return. Omit to return all fields.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CarrierProfile](alphaloops/models/carrier_profile.py), [GetCarrierByMcErrorBody](alphaloops/errors/get_carrier_by_mc_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CarrierProfile](alphaloops/models/carrier_profile.py)</code> -- Full carrier profile

**On `Failure`**: `error` is <code>[GetCarrierByMcErrorBody](alphaloops/errors/get_carrier_by_mc_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_connections(dot_number: str, *, limit: int | None = 50, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ConnectionsResponse, GetCarrierConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a carrier's corporate connections graph — shared officers, addresses, phones, emails, and equipment linking it to other carriers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_connections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierConnectionsErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_connections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ConnectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Max results (default: 50, max: 200)<br>**Default**: <code>50</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[ConnectionsResponse](alphaloops/models/connections_response.py), [GetCarrierConnectionsErrorBody](alphaloops/errors/get_carrier_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ConnectionsResponse](alphaloops/models/connections_response.py)</code> -- Connection graph nodes and edges

**On `Failure`**: `error` is <code>[GetCarrierConnectionsErrorBody](alphaloops/errors/get_carrier_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_crashes(dot_number: str, *, start_date: Date | None = None, end_date: Date | None = None, severity: SeverityFatalOrStr | None = None, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CrashesResponse, GetCarrierCrashesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns reported crash history with details, severity, and contributing factors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_crashes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrashesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierCrashesErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_crashes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CrashesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierCrashesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>start_date</code> | <code>Date \| None</code> | Filter from date (ISO 8601, e.g. "2024-01-01")<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | Filter to date (ISO 8601, e.g. "2024-12-31")<br>**Default**: <code>None</code> |
| <code>severity</code> | <code>[SeverityFatalOrStr](alphaloops/models/enums/severity_fatal.py) \| None</code> | Filter by severity<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 25, max: 100)<br>**Default**: <code>25</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CrashesResponse](alphaloops/models/crashes_response.py), [GetCarrierCrashesErrorBody](alphaloops/errors/get_carrier_crashes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CrashesResponse](alphaloops/models/crashes_response.py)</code> -- Paginated crash records

**On `Failure`**: `error` is <code>[GetCarrierCrashesErrorBody](alphaloops/errors/get_carrier_crashes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_custom_data(dot_number: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomDataCarrierResponse, GetCarrierCustomDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The account’s custom-data record for one carrier. A miss returns 200 with found: false, never 404. Leading-zero requests are retried with zeros stripped (one direction only); the response echoes the requested dot_number.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_custom_data("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataCarrierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierCustomDataErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_custom_data("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataCarrierResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierCustomDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier’s USDOT number |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CustomDataCarrierResponse](alphaloops/models/custom_data_carrier_response.py), [GetCarrierCustomDataErrorBody](alphaloops/errors/get_carrier_custom_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomDataCarrierResponse](alphaloops/models/custom_data_carrier_response.py)</code> -- Record, or a found: false sentinel

**On `Failure`**: `error` is <code>[GetCarrierCustomDataErrorBody](alphaloops/errors/get_carrier_custom_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_equipment_for_sale(dot_number: str, *, limit: int | None = 25, page: int | None = 1, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EquipmentForSaleResponse, GetCarrierEquipmentForSaleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cross-references the VINs this carrier has been inspected with against a marketplace dataset of trucks and trailers currently (or recently) listed for sale. Returns one row per matching VIN, sorted by most recent inspection date. Empty results are common.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_equipment_for_sale("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EquipmentForSaleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierEquipmentForSaleErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_equipment_for_sale("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EquipmentForSaleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierEquipmentForSaleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 25, max: 200)<br>**Default**: <code>25</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[EquipmentForSaleResponse](alphaloops/models/equipment_for_sale_response.py), [GetCarrierEquipmentForSaleErrorBody](alphaloops/errors/get_carrier_equipment_for_sale_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EquipmentForSaleResponse](alphaloops/models/equipment_for_sale_response.py)</code> -- Paginated equipment-marketplace matches

**On `Failure`**: `error` is <code>[GetCarrierEquipmentForSaleErrorBody](alphaloops/errors/get_carrier_equipment_for_sale_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_inspections(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InspectionsResponse, GetCarrierInspectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns roadside inspection history with metadata and out-of-service counts. Use /v1/inspections/{inspection_id}/violations to get violation details for a specific inspection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_inspections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InspectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierInspectionsErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_inspections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InspectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierInspectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 50, max: 200)<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of results to skip (default: 0)<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[InspectionsResponse](alphaloops/models/inspections_response.py), [GetCarrierInspectionsErrorBody](alphaloops/errors/get_carrier_inspections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InspectionsResponse](alphaloops/models/inspections_response.py)</code> -- Paginated inspection records

**On `Failure`**: `error` is <code>[GetCarrierInspectionsErrorBody](alphaloops/errors/get_carrier_inspections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_insurance(dot_number: str, *, limit: int | None = 50, page: int | None = 1, sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE, sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC, insurance_type: str | None = None, insurer: str | None = None, min_coverage: int | None = None, date_from: Date | None = None, date_to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InsuranceResponse, GetCarrierInsuranceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve insurance filings (BIPD, cargo, bond) for a carrier from the FMCSA insurance table. Includes policy numbers, coverage limits, and insurer details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_insurance("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsuranceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierInsuranceErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_insurance("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsuranceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierInsuranceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 50, max: 500)<br>**Default**: <code>50</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>sort_by</code> | <code>[SortByOrStr](alphaloops/models/enums/sort_by.py) \| None</code> | Sort field<br>**Default**: <code>SortBy.EFFECTIVE_DATE</code> |
| <code>sort_order</code> | <code>[SortOrderVariantMzkjsfOrStr](alphaloops/models/enums/sort_order_variant_mzkjsf.py) \| None</code> | Sort direction<br>**Default**: <code>SortOrderVariantMzkjsf.DESC</code> |
| <code>insurance_type</code> | <code>str \| None</code> | Filter by insurance type code (e.g. BIPD, CARGO, BOND)<br>**Default**: <code>None</code> |
| <code>insurer</code> | <code>str \| None</code> | Partial match on insurance company name<br>**Default**: <code>None</code> |
| <code>min_coverage</code> | <code>int \| None</code> | Minimum BIPD dollar limit<br>**Default**: <code>None</code> |
| <code>date_from</code> | <code>Date \| None</code> | Effective date start (ISO date)<br>**Default**: <code>None</code> |
| <code>date_to</code> | <code>Date \| None</code> | Effective date end (ISO date)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[InsuranceResponse](alphaloops/models/insurance_response.py), [GetCarrierInsuranceErrorBody](alphaloops/errors/get_carrier_insurance_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InsuranceResponse](alphaloops/models/insurance_response.py)</code> -- Paginated insurance filings

**On `Failure`**: `error` is <code>[GetCarrierInsuranceErrorBody](alphaloops/errors/get_carrier_insurance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_insurance_by_mc(mc_number: str, *, limit: int | None = 50, page: int | None = 1, sort_by: SortByOrStr | None = SortBy.EFFECTIVE_DATE, sort_order: SortOrderVariantMzkjsfOrStr | None = SortOrderVariantMzkjsf.DESC, insurance_type: str | None = None, insurer: str | None = None, min_coverage: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InsuranceResponse, GetCarrierInsuranceByMcErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve insurance filings by MC docket number. Same response shape and filters as the DOT-based insurance endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_insurance_by_mc("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsuranceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierInsuranceByMcErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_insurance_by_mc("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsuranceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierInsuranceByMcErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mc_number</code> | <code>str</code> | MC docket number (numeric) |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 50, max: 500)<br>**Default**: <code>50</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>sort_by</code> | <code>[SortByOrStr](alphaloops/models/enums/sort_by.py) \| None</code> | Sort field<br>**Default**: <code>SortBy.EFFECTIVE_DATE</code> |
| <code>sort_order</code> | <code>[SortOrderVariantMzkjsfOrStr](alphaloops/models/enums/sort_order_variant_mzkjsf.py) \| None</code> | Sort direction<br>**Default**: <code>SortOrderVariantMzkjsf.DESC</code> |
| <code>insurance_type</code> | <code>str \| None</code> | Filter by insurance type code<br>**Default**: <code>None</code> |
| <code>insurer</code> | <code>str \| None</code> | Partial match on insurance company name<br>**Default**: <code>None</code> |
| <code>min_coverage</code> | <code>int \| None</code> | Minimum BIPD dollar limit<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[InsuranceResponse](alphaloops/models/insurance_response.py), [GetCarrierInsuranceByMcErrorBody](alphaloops/errors/get_carrier_insurance_by_mc_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InsuranceResponse](alphaloops/models/insurance_response.py)</code> -- Paginated insurance filings

**On `Failure`**: `error` is <code>[GetCarrierInsuranceByMcErrorBody](alphaloops/errors/get_carrier_insurance_by_mc_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_mc_sales(dot_number: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[McSalesResponse, GetCarrierMcSalesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns any authority-for-sale listings (Facebook groups, Telegram channels, BizBuySell, etc.) linked to this carrier's DOT number, with seller info, asking prices, post URLs, and matching reasoning. Returns found: false with mc_sale: null when no listings are linked.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_mc_sales(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type McSalesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierMcSalesErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_mc_sales(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type McSalesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierMcSalesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>int</code> | The carrier's USDOT number |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[McSalesResponse](alphaloops/models/mc_sales_response.py), [GetCarrierMcSalesErrorBody](alphaloops/errors/get_carrier_mc_sales_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[McSalesResponse](alphaloops/models/mc_sales_response.py)</code> -- Authority-for-sale listings, or a found: false sentinel when none are linked

**On `Failure`**: `error` is <code>[GetCarrierMcSalesErrorBody](alphaloops/errors/get_carrier_mc_sales_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_news(dot_number: str, *, start_date: Date | None = None, end_date: Date | None = None, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None) -> ApiResult[NewsResponse, GetCarrierNewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns recent news articles and press mentions related to the carrier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_news("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierNewsErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_news("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type NewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierNewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>start_date</code> | <code>Date \| None</code> | Filter from date (ISO 8601)<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | Filter to date (ISO 8601)<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 25, max: 100)<br>**Default**: <code>25</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[NewsResponse](alphaloops/models/news_response.py), [GetCarrierNewsErrorBody](alphaloops/errors/get_carrier_news_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[NewsResponse](alphaloops/models/news_response.py)</code> -- Paginated news articles

**On `Failure`**: `error` is <code>[GetCarrierNewsErrorBody](alphaloops/errors/get_carrier_news_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_overview(dot_number: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OverviewResponse, GetCarrierOverviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an AI-generated summary overview of a carrier including key highlights.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_overview("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OverviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierOverviewErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_overview("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OverviewResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierOverviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[OverviewResponse](alphaloops/models/overview_response.py), [GetCarrierOverviewErrorBody](alphaloops/errors/get_carrier_overview_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OverviewResponse](alphaloops/models/overview_response.py)</code> -- AI-generated overview and highlights

**On `Failure`**: `error` is <code>[GetCarrierOverviewErrorBody](alphaloops/errors/get_carrier_overview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_risk_signals(dot_number: str, *, force_refresh: bool | None = False, include_equipment: bool | None = True, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RiskSignalsResponse, GetCarrierRiskSignalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Aggregated carrier risk assessment in a single call. Returns an AI-generated risk score (0-10) and level, plus six signal categories — authority-for-sale listings, equipment-for-sale marketplace matches, financial-distress indicators, fraud/chameleon patterns, historical authority/insurance/change-event patterns, and recent news sentiment. Each category carries a derived level of "high", "medium", "clear", or "unknown". The risk summary is cached; pass force_refresh=true to force regeneration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_risk_signals("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RiskSignalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierRiskSignalsErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_risk_signals("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RiskSignalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierRiskSignalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>force_refresh</code> | <code>bool \| None</code> | Set to true to bypass the cached risk summary and regenerate it from current signals (slower).<br>**Default**: <code>False</code> |
| <code>include_equipment</code> | <code>bool \| None</code> | Set to false to skip the equipment-marketplace VIN lookup for a faster response.<br>**Default**: <code>True</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[RiskSignalsResponse](alphaloops/models/risk_signals_response.py), [GetCarrierRiskSignalsErrorBody](alphaloops/errors/get_carrier_risk_signals_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RiskSignalsResponse](alphaloops/models/risk_signals_response.py)</code> -- Scored risk header plus six derived signal categories

**On `Failure`**: `error` is <code>[GetCarrierRiskSignalsErrorBody](alphaloops/errors/get_carrier_risk_signals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_safety_benchmark(dot_number: str, *, peer_group: str | None = "industry", include: str | None = None, peer_key: str | None = None, violations_limit: int | None = 25, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SafetyBenchmarkResponse, GetCarrierSafetyBenchmarkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A carrier’s safety standing: a FIXED overall score and letter grade (computed once against the canonical peer model — it never changes with the lens) plus a peer comparison re-framed against whichever peer_group you pick. Percentiles are always oriented so 100 is best. Check peer_group.reliable before presenting comparisons; thin buckets (n < 384) are returned flagged, never hidden. Data refreshes weekly (as_of). 404 no_benchmark means the carrier has no inspection history, not an invalid DOT.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_safety_benchmark("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SafetyBenchmarkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierSafetyBenchmarkErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_safety_benchmark("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SafetyBenchmarkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierSafetyBenchmarkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier’s USDOT number |
| <code>peer_group</code> | <code>str \| None</code> | Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return 400.<br>**Default**: <code>"industry"</code> |
| <code>include</code> | <code>str \| None</code> | Comma-separated subset of: overall, categories, metrics, violations, flags (default: all five)<br>**Default**: <code>None</code> |
| <code>peer_key</code> | <code>str \| None</code> | Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks \| Local") instead of the carrier’s own<br>**Default**: <code>None</code> |
| <code>violations_limit</code> | <code>int \| None</code> | Max inline violation rows; page the /violations sub-resource for the full list<br>**Default**: <code>25</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[SafetyBenchmarkResponse](alphaloops/models/safety_benchmark_response.py), [GetCarrierSafetyBenchmarkErrorBody](alphaloops/errors/get_carrier_safety_benchmark_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SafetyBenchmarkResponse](alphaloops/models/safety_benchmark_response.py)</code> -- Fixed standing plus the requested sections framed by the chosen lens

**On `Failure`**: `error` is <code>[GetCarrierSafetyBenchmarkErrorBody](alphaloops/errors/get_carrier_safety_benchmark_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_safety_benchmark_violations(dot_number: str, *, peer_group: str | None = "industry", peer_key: str | None = None, limit: int | None = 25, page: int | None = 1, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SafetyBenchmarkViolationsPage, GetCarrierSafetyBenchmarkViolationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The violations section of the safety benchmark on its own, paginated. Same peer framing and row shape as the parent endpoint, sorted worst over-index first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_safety_benchmark_violations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SafetyBenchmarkViolationsPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierSafetyBenchmarkViolationsErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_safety_benchmark_violations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SafetyBenchmarkViolationsPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierSafetyBenchmarkViolationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier’s USDOT number |
| <code>peer_group</code> | <code>str \| None</code> | Comparison lens — any group_type from GET /v1/peer-groups (33 lenses). Unknown values return 400.<br>**Default**: <code>"industry"</code> |
| <code>peer_key</code> | <code>str \| None</code> | Advanced: compare against a specific peer bucket (e.g. "2-5 Trucks \| Local") instead of the carrier’s own<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>25</code> |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[SafetyBenchmarkViolationsPage](alphaloops/models/safety_benchmark_violations_page.py), [GetCarrierSafetyBenchmarkViolationsErrorBody](alphaloops/errors/get_carrier_safety_benchmark_violations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SafetyBenchmarkViolationsPage](alphaloops/models/safety_benchmark_violations_page.py)</code> -- One page of violation standings

**On `Failure`**: `error` is <code>[GetCarrierSafetyBenchmarkViolationsErrorBody](alphaloops/errors/get_carrier_safety_benchmark_violations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_timeline(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, category: str | None = None, date_from: Date | None = None, date_to: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TimelineResponse, GetCarrierTimelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Merged chronological feed of carrier change events and authority history. Combines field-level changes from monthly FMCSA census diffs (contact, address, fleet, operations, authority, people) with authority history records.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_timeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TimelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierTimelineErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_timeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TimelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierTimelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Max results (default: 50, max: 200)<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of results to skip (default: 0)<br>**Default**: <code>0</code> |
| <code>category</code> | <code>str \| None</code> | Comma-separated categories: contact, address, fleet, operations, authority, people<br>**Default**: <code>None</code> |
| <code>date_from</code> | <code>Date \| None</code> | Start date (ISO date)<br>**Default**: <code>None</code> |
| <code>date_to</code> | <code>Date \| None</code> | End date (ISO date)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[TimelineResponse](alphaloops/models/timeline_response.py), [GetCarrierTimelineErrorBody](alphaloops/errors/get_carrier_timeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TimelineResponse](alphaloops/models/timeline_response.py)</code> -- Merged timeline of change events and authority actions

**On `Failure`**: `error` is <code>[GetCarrierTimelineErrorBody](alphaloops/errors/get_carrier_timeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_trailers(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrailersResponse, GetCarrierTrailersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the carrier's registered trailer fleet. Includes VIN, manufacturer, type, and reefer status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_trailers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrailersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierTrailersErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_trailers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrailersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierTrailersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 50, max: 200)<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of results to skip (default: 0)<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[TrailersResponse](alphaloops/models/trailers_response.py), [GetCarrierTrailersErrorBody](alphaloops/errors/get_carrier_trailers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrailersResponse](alphaloops/models/trailers_response.py)</code> -- Paginated trailer fleet

**On `Failure`**: `error` is <code>[GetCarrierTrailersErrorBody](alphaloops/errors/get_carrier_trailers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_carrier_trucks(dot_number: str, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TrucksResponse, GetCarrierTrucksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the carrier's registered truck fleet. Includes VIN, make, model, engine specs, weight, and manufacturing details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_carrier_trucks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrucksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierTrucksErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_carrier_trucks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TrucksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCarrierTrucksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 50, max: 200)<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of results to skip (default: 0)<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[TrucksResponse](alphaloops/models/trucks_response.py), [GetCarrierTrucksErrorBody](alphaloops/errors/get_carrier_trucks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TrucksResponse](alphaloops/models/trucks_response.py)</code> -- Paginated truck fleet

**On `Failure`**: `error` is <code>[GetCarrierTrucksErrorBody](alphaloops/errors/get_carrier_trucks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_similar_carriers(dot_number: str, *, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SimilarResponse, GetSimilarCarriersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Find carriers similar to the specified carrier based on fleet size, location, cargo type, and other attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.get_similar_carriers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SimilarResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSimilarCarriersErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.get_similar_carriers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SimilarResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSimilarCarriersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str</code> | The carrier's USDOT number |
| <code>limit</code> | <code>int \| None</code> | Max results (default: 20, max: 100)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[SimilarResponse](alphaloops/models/similar_response.py), [GetSimilarCarriersErrorBody](alphaloops/errors/get_similar_carriers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SimilarResponse](alphaloops/models/similar_response.py)</code> -- Ranked list of similar carriers

**On `Failure`**: `error` is <code>[GetSimilarCarriersErrorBody](alphaloops/errors/get_similar_carriers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query_carriers(body: CarrierQueryRequest | CarrierQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CarrierQueryResponse, QueryCarriersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Filtered search with include/exclude conditions, geo-radius search, sorting, and field projection. No company name required — filter by state, fleet size, cargo type, technology, authority status, revenue, and more.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.query_carriers(CarrierQueryRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierQueryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryCarriersErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.query_carriers(CarrierQueryRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierQueryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryCarriersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CarrierQueryRequest](alphaloops/models/carrier_query_request.py) \| [CarrierQueryRequestDict](alphaloops/models/carrier_query_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CarrierQueryResponse](alphaloops/models/carrier_query_response.py), [QueryCarriersErrorBody](alphaloops/errors/query_carriers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CarrierQueryResponse](alphaloops/models/carrier_query_response.py)</code> -- Paginated, optionally field-projected carrier results

**On `Failure`**: `error` is <code>[QueryCarriersErrorBody](alphaloops/errors/query_carriers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_carriers(company_name: str, *, domain: str | None = None, state: str | None = None, city: str | None = None, page: int | None = 1, limit: int | None = 10, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CarrierSearchResponse, SearchCarriersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Match a company to a carrier by name, domain, state, and city. Returns ranked results with a confidence score. At minimum, company_name is required.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.carriers.with_raw_response.search_carriers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchCarriersErrorBody
```

**Async**

```python
result = await async_client.carriers.with_raw_response.search_carriers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CarrierSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchCarriersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company_name</code> | <code>str</code> | Company name to match against (fuzzy matching) |
| <code>domain</code> | <code>str \| None</code> | Company website domain (e.g. "swifttrans.com") — improves match accuracy<br>**Default**: <code>None</code> |
| <code>state</code> | <code>str \| None</code> | State abbreviation (e.g. "TX", "CA")<br>**Default**: <code>None</code> |
| <code>city</code> | <code>str \| None</code> | City name (e.g. "Phoenix", "Dallas")<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 10, max: 50)<br>**Default**: <code>10</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CarrierSearchResponse](alphaloops/models/carrier_search_response.py), [SearchCarriersErrorBody](alphaloops/errors/search_carriers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CarrierSearchResponse](alphaloops/models/carrier_search_response.py)</code> -- Paginated search results with confidence scores

**On `Failure`**: `error` is <code>[SearchCarriersErrorBody](alphaloops/errors/search_carriers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contacts

> Source: [Contacts](alphaloops/apis/contacts.py)

<details>
<summary><code>def enrich_contact(contact_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EnrichedContact, EnrichContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns verified emails, phone numbers, skills, full work history, education, and social profiles. Consumes 1 enrichment credit per new lookup (cached results are free). Returns HTTP 402 when credits are exhausted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.enrich_contact("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnrichedContact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnrichContactErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.enrich_contact("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnrichedContact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnrichContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>contact_id</code> | <code>str</code> | The contact ID returned from /v1/contacts/search |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[EnrichedContact](alphaloops/models/enriched_contact.py), [EnrichContactErrorBody](alphaloops/errors/enrich_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EnrichedContact](alphaloops/models/enriched_contact.py)</code> -- Enriched contact profile

**On `Failure`**: `error` is <code>[EnrichContactErrorBody](alphaloops/errors/enrich_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_contacts(*, dot_number: str | None = None, company_name: str | None = None, job_title: str | None = None, job_title_levels: JobTitleLevelsOrStr | None = None, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ContactSearchResponse, SearchContactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns professional profiles including name, title, seniority, social profiles, and industry. Use dot_number or company_name to search. Note: This endpoint may return HTTP 202 with a Retry-After header if contacts are still being fetched — retry after the specified delay.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contacts.with_raw_response.search_contacts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchContactsErrorBody
```

**Async**

```python
result = await async_client.contacts.with_raw_response.search_contacts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContactSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>dot_number</code> | <code>str \| None</code> | The carrier's USDOT number<br>**Default**: <code>None</code> |
| <code>company_name</code> | <code>str \| None</code> | Company name to search (required if dot_number not provided)<br>**Default**: <code>None</code> |
| <code>job_title</code> | <code>str \| None</code> | Filter by job title keyword (e.g. "safety", "operations")<br>**Default**: <code>None</code> |
| <code>job_title_levels</code> | <code>[JobTitleLevelsOrStr](alphaloops/models/enums/job_title_levels.py) \| None</code> | Filter by seniority level<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 25, max: 100)<br>**Default**: <code>25</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[ContactSearchResponse](alphaloops/models/contact_search_response.py), [SearchContactsErrorBody](alphaloops/errors/search_contacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ContactSearchResponse](alphaloops/models/contact_search_response.py)</code> -- Paginated contact results

**On `Failure`**: `error` is <code>[SearchContactsErrorBody](alphaloops/errors/search_contacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomData

> Source: [CustomData](alphaloops/apis/custom_data.py)

<details>
<summary><code>def get_custom_data_fields(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomDataFieldsResponse, GetCustomDataFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Whether custom data is enabled for the calling account, and the schema of the exposed fields. Safe capability probe: a key without custom data receives 200 with custom_data_enabled: false, never 403. Call this before using the custom-data endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data.with_raw_response.get_custom_data_fields()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataFieldsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDataFieldsErrorBody
```

**Async**

```python
result = await async_client.custom_data.with_raw_response.get_custom_data_fields()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataFieldsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDataFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CustomDataFieldsResponse](alphaloops/models/custom_data_fields_response.py), [GetCustomDataFieldsErrorBody](alphaloops/errors/get_custom_data_fields_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomDataFieldsResponse](alphaloops/models/custom_data_fields_response.py)</code> -- Capability flag and field schema

**On `Failure`**: `error` is <code>[GetCustomDataFieldsErrorBody](alphaloops/errors/get_custom_data_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429, 503 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_data(*, limit: int | None = 100, page: int | None = 1, cursor: str | None = None, dot_number: str | None = None, updated_after: RFC3339DateTime | None = None, updated_before: RFC3339DateTime | None = None, sort_by: SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr | None = SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomDataCollectionResponse, ListCustomDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Paginated collection of the account’s custom-data records. Page mode for browsing; cursor (keyset) mode — required for full exports — forces dot_number ascending order (lexicographic; dot_number is a string). Use updated_after for incremental sync after an initial export. Full exports typically exceed the default daily quota; contact support to arrange a limit increase first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data.with_raw_response.list_custom_data()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDataErrorBody
```

**Async**

```python
result = await async_client.custom_data.with_raw_response.list_custom_data()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>100</code> |
| <code>page</code> | <code>int \| None</code> | 1-based. Mutually exclusive with cursor (400 if both are sent).<br>**Default**: <code>1</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque next_cursor from a previous response. Follow until has_more is false.<br>**Default**: <code>None</code> |
| <code>dot_number</code> | <code>str \| None</code> | Comma-separated list of up to 50 DOT numbers (each 1-8 digits); use POST /v1/custom-data/lookup for larger batches<br>**Default**: <code>None</code> |
| <code>updated_after</code> | <code>RFC3339DateTime \| None</code> | ISO-8601; records loaded on/after<br>**Default**: <code>None</code> |
| <code>updated_before</code> | <code>RFC3339DateTime \| None</code> | ISO-8601; date-only values include the whole day<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr](alphaloops/models/enums/sort_by_alpha_loops_fmcsa_carrier_data_custom_data_api.py) \| None</code> | Ignored in cursor mode; other values return 400<br>**Default**: <code>SortByAlphaLoopsFmcsaCarrierDataCustomDataApi.UPDATED_AT</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](alphaloops/models/enums/sort_order.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortOrder.DESC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CustomDataCollectionResponse](alphaloops/models/custom_data_collection_response.py), [ListCustomDataErrorBody](alphaloops/errors/list_custom_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomDataCollectionResponse](alphaloops/models/custom_data_collection_response.py)</code> -- Records with page- or cursor-mode pagination

**On `Failure`**: `error` is <code>[ListCustomDataErrorBody](alphaloops/errors/list_custom_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def lookup_custom_data(body: CustomDataLookupRequest | CustomDataLookupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomDataLookupResponse, LookupCustomDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Custom-data records for up to 500 DOT numbers in one call. Records come back under the requested DOT number; misses are listed in missing_dot_numbers. Optional fields projection narrows the returned custom_data keys.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data.with_raw_response.lookup_custom_data(
    CustomDataLookupRequest(dot_numbers=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataLookupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupCustomDataErrorBody
```

**Async**

```python
result = await async_client.custom_data.with_raw_response.lookup_custom_data(
    CustomDataLookupRequest(dot_numbers=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomDataLookupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupCustomDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDataLookupRequest](alphaloops/models/custom_data_lookup_request.py) \| [CustomDataLookupRequestDict](alphaloops/models/custom_data_lookup_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[CustomDataLookupResponse](alphaloops/models/custom_data_lookup_response.py), [LookupCustomDataErrorBody](alphaloops/errors/lookup_custom_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomDataLookupResponse](alphaloops/models/custom_data_lookup_response.py)</code> -- Batch results with found/missing partition

**On `Failure`**: `error` is <code>[LookupCustomDataErrorBody](alphaloops/errors/lookup_custom_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Inspections

> Source: [Inspections](alphaloops/apis/inspections.py)

<details>
<summary><code>def get_inspection_violations(inspection_id: str, *, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ViolationsResponse, GetInspectionViolationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve all violations from a specific roadside inspection. Use the inspection report number returned from the Inspections endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.inspections.with_raw_response.get_inspection_violations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViolationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInspectionViolationsErrorBody
```

**Async**

```python
result = await async_client.inspections.with_raw_response.get_inspection_violations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViolationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInspectionViolationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>inspection_id</code> | <code>str</code> | The inspection report number |
| <code>page</code> | <code>int \| None</code> | Page number (default: 1)<br>**Default**: <code>1</code> |
| <code>limit</code> | <code>int \| None</code> | Results per page (default: 25, max: 100)<br>**Default**: <code>25</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[ViolationsResponse](alphaloops/models/violations_response.py), [GetInspectionViolationsErrorBody](alphaloops/errors/get_inspection_violations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ViolationsResponse](alphaloops/models/violations_response.py)</code> -- Paginated violation records

**On `Failure`**: `error` is <code>[GetInspectionViolationsErrorBody](alphaloops/errors/get_inspection_violations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vin_inspection_history(vin: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VinInspectionResponse, GetVinInspectionHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Look up the inspection history for a VIN. Returns the unique DOT numbers the VIN has been associated with (with last date seen on each), plus the unique FIPS-coded county locations where the VIN has been inspected. Capped at the 5,000 most-recent inspections; successful responses are edge-cached for 24h.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.inspections.with_raw_response.get_vin_inspection_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VinInspectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVinInspectionHistoryErrorBody
```

**Async**

```python
result = await async_client.inspections.with_raw_response.get_vin_inspection_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VinInspectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVinInspectionHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vin</code> | <code>str</code> | Vehicle Identification Number (case-insensitive — normalized to uppercase server-side) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[VinInspectionResponse](alphaloops/models/vin_inspection_response.py), [GetVinInspectionHistoryErrorBody](alphaloops/errors/get_vin_inspection_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VinInspectionResponse](alphaloops/models/vin_inspection_response.py)</code> -- VIN inspection history aggregated by DOT and location

**On `Failure`**: `error` is <code>[GetVinInspectionHistoryErrorBody](alphaloops/errors/get_vin_inspection_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## McSaleListings

> Source: [McSaleListings](alphaloops/apis/mc_sale_listings.py)

<details>
<summary><code>def list_mc_sale_listings(*, limit: int | None = 25, cursor: str | None = None, source: str | None = None, posted_after: RFC3339DateTime | None = None, posted_before: RFC3339DateTime | None = None, state: str | None = None, min_price: float | None = None, max_price: float | None = None, amazon_status: str | None = None, highway_setup: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[McSaleListingsFeedResponse, ListMcSaleListingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cursor-paginated feed of raw listings across all monitored sale channels and marketplaces, independent of carrier resolution. Ordered posted-at descending; follow next_cursor until has_more is false. Offset/page params return 400.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mc_sale_listings.with_raw_response.list_mc_sale_listings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type McSaleListingsFeedResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMcSaleListingsErrorBody
```

**Async**

```python
result = await async_client.mc_sale_listings.with_raw_response.list_mc_sale_listings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type McSaleListingsFeedResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMcSaleListingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>25</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque next_cursor from a previous response<br>**Default**: <code>None</code> |
| <code>source</code> | <code>str \| None</code> | Comma-separated subset of: facebook_group, facebook_page, telegram, mcxchange, bizbuysell<br>**Default**: <code>None</code> |
| <code>posted_after</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>posted_before</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>state</code> | <code>str \| None</code> | 2-letter authority state extracted from the post<br>**Default**: <code>None</code> |
| <code>min_price</code> | <code>float \| None</code> | Only listings with a parsed price >= this (parsed prices are bounded $1-$1M)<br>**Default**: <code>None</code> |
| <code>max_price</code> | <code>float \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>amazon_status</code> | <code>str \| None</code> | Live \| Suspended \| Not Applicable — sources without Amazon metadata are excluded when set<br>**Default**: <code>None</code> |
| <code>highway_setup</code> | <code>bool \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[McSaleListingsFeedResponse](alphaloops/models/mc_sale_listings_feed_response.py), [ListMcSaleListingsErrorBody](alphaloops/errors/list_mc_sale_listings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[McSaleListingsFeedResponse](alphaloops/models/mc_sale_listings_feed_response.py)</code> -- One page of the raw listings feed

**On `Failure`**: `error` is <code>[ListMcSaleListingsErrorBody](alphaloops/errors/list_mc_sale_listings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## McSales

> Source: [McSales](alphaloops/apis/mc_sales.py)

<details>
<summary><code>def list_mc_sales(*, limit: int | None = 25, page: int | None = 1, sort_by: SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr | None = SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT, sort_order: SortOrderOrStr | None = SortOrder.DESC, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, updated_after: RFC3339DateTime | None = None, updated_before: RFC3339DateTime | None = None, state: str | None = None, min_confidence: float | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[McSalesCollectionResponse, ListMcSalesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Paginated collection of every carrier-resolved authority-for-sale record (one row per DOT), same row shape as /v1/carriers/{dot_number}/mc-sales. Built for bulk export and incremental sync: pass updated_after with sort_by=updated_at&sort_order=asc to sync changes since your last pull.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mc_sales.with_raw_response.list_mc_sales()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type McSalesCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMcSalesErrorBody
```

**Async**

```python
result = await async_client.mc_sales.with_raw_response.list_mc_sales()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type McSalesCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMcSalesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>25</code> |
| <code>page</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>1</code> |
| <code>sort_by</code> | <code>[SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr](alphaloops/models/enums/sort_by_alpha_loops_fmcsa_carrier_data_mc_sales_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortByAlphaLoopsFmcsaCarrierDataMcSalesApi.UPDATED_AT</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](alphaloops/models/enums/sort_order.py) \| None</code> | Value sent with the request.<br>**Default**: <code>SortOrder.DESC</code> |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>updated_after</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>updated_before</code> | <code>RFC3339DateTime \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>state</code> | <code>str \| None</code> | 2-letter carrier state<br>**Default**: <code>None</code> |
| <code>min_confidence</code> | <code>float \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[McSalesCollectionResponse](alphaloops/models/mc_sales_collection_response.py), [ListMcSalesErrorBody](alphaloops/errors/list_mc_sales_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[McSalesCollectionResponse](alphaloops/models/mc_sales_collection_response.py)</code> -- One page of resolved records

**On `Failure`**: `error` is <code>[ListMcSalesErrorBody](alphaloops/errors/list_mc_sales_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PeerGroups

> Source: [PeerGroups](alphaloops/apis/peer_groups.py)

<details>
<summary><code>def list_peer_groups(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PeerGroupsResponse, ListPeerGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The 33 peer framings accepted by the peer_group parameter: industry, 7 single axes, 21 axis pairs, and the 4 canonical scoring groups the fixed grade is computed against. Static metadata — call once to build a lens picker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.peer_groups.with_raw_response.list_peer_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PeerGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPeerGroupsErrorBody
```

**Async**

```python
result = await async_client.peer_groups.with_raw_response.list_peer_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PeerGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPeerGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[PeerGroupsResponse](alphaloops/models/peer_groups_response.py), [ListPeerGroupsErrorBody](alphaloops/errors/list_peer_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PeerGroupsResponse](alphaloops/models/peer_groups_response.py)</code> -- All peer-group definitions plus the reliability threshold

**On `Failure`**: `error` is <code>[ListPeerGroupsErrorBody](alphaloops/errors/list_peer_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Vins

> Source: [Vins](alphaloops/apis/vins.py)

<details>
<summary><code>def lookup_vins(*, vin: str | None = None, vins: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VinsResponse, LookupVinsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For each VIN, returns its FMCSA inspection-unit history, most recent sighting, every DOT it has been associated with, and whether it has ever been listed for sale. Accepts a single VIN or a comma-separated list via query params. Max 100 VINs per request; results preserve input order and include misses (found: false).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vins.with_raw_response.lookup_vins()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VinsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupVinsErrorBody
```

**Async**

```python
result = await async_client.vins.with_raw_response.lookup_vins()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VinsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupVinsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vin</code> | <code>str \| None</code> | A single VIN to look up (e.g. ?vin=3AKJHHDR3RSUV5213). Case-insensitive.<br>**Default**: <code>None</code> |
| <code>vins</code> | <code>str \| None</code> | Comma-separated list of VINs (e.g. ?vins=VIN1,VIN2,VIN3). Max 100.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[VinsResponse](alphaloops/models/vins_response.py), [LookupVinsErrorBody](alphaloops/errors/lookup_vins_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VinsResponse](alphaloops/models/vins_response.py)</code> -- Per-VIN lookup results in input order

**On `Failure`**: `error` is <code>[LookupVinsErrorBody](alphaloops/errors/lookup_vins_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def lookup_vins_batch(body: V1VinsRequest | V1VinsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VinsResponse, LookupVinsBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Batch form of the VIN lookup. Send a JSON array of VINs in the request body. Max 100 VINs per request; results preserve input order and include misses (found: false).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vins.with_raw_response.lookup_vins_batch(V1VinsRequest(vins=["some example string"]))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VinsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupVinsBatchErrorBody
```

**Async**

```python
result = await async_client.vins.with_raw_response.lookup_vins_batch(V1VinsRequest(vins=["some example string"]))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VinsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupVinsBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1VinsRequest](alphaloops/models/v1_vins_request.py) \| [V1VinsRequestDict](alphaloops/models/v1_vins_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](alphaloops/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](alphaloops/core/results.py)&#91;[VinsResponse](alphaloops/models/vins_response.py), [LookupVinsBatchErrorBody](alphaloops/errors/lookup_vins_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VinsResponse](alphaloops/models/vins_response.py)</code> -- Per-VIN lookup results in input order

**On `Failure`**: `error` is <code>[LookupVinsBatchErrorBody](alphaloops/errors/lookup_vins_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](alphaloops/models/error.py)</code> |
| anything unmapped | <code>[RawError](alphaloops/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

