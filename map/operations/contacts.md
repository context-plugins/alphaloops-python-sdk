<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contacts — operations

Accessor: `client.contacts` · Source: `alphaloops/apis/contacts.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contacts.enrich_contact

- **Route**: `GET /v1/contacts/{contact_id}/enrich`
- **Auth**: `bearer_auth`
- **Signature**: `def enrich_contact(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path
- **Returns (parsed)**: `EnrichedContact`
- **Returns (raw)**: `ApiResult[EnrichedContact, EnrichContactErrorBody]`
- **Error**: `EnrichContactErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 402, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnrichedContact` | `alphaloops/models/enriched_contact.py` |
| `EnrichContactErrorBody` | `alphaloops/errors/enrich_contact_error.py` |
| `Error` | `alphaloops/models/error.py` |

### client.contacts.search_contacts

- **Route**: `GET /v1/contacts/search`
- **Auth**: `bearer_auth`
- **Signature**: `def search_contacts(*, dot_number: str | None = None, company_name: str | None = None, job_title: str | None = None, job_title_levels: JobTitleLevelsOrStr | None = None, page: int | None = 1, limit: int | None = 25, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `dot_number` — query · `company_name` — query · `job_title` — query · `job_title_levels` — query · `page` — query · `limit` — query
- **Returns (parsed)**: `ContactSearchResponse`
- **Returns (raw)**: `ApiResult[ContactSearchResponse, SearchContactsErrorBody]`
- **Error**: `SearchContactsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobTitleLevelsOrStr` | `alphaloops/models/enums/job_title_levels.py` |
| `ContactSearchResponse` | `alphaloops/models/contact_search_response.py` |
| `SearchContactsErrorBody` | `alphaloops/errors/search_contacts_error.py` |
| `Error` | `alphaloops/models/error.py` |

