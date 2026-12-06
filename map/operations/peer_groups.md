<!-- Generated file — do not edit; regenerated with the SDK. -->

# PeerGroups — operations

Accessor: `client.peer_groups` · Source: `alphaloops/apis/peer_groups.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.peer_groups.list_peer_groups

- **Route**: `GET /v1/peer-groups`
- **Auth**: `bearer_auth`
- **Signature**: `def list_peer_groups(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `PeerGroupsResponse`
- **Returns (raw)**: `ApiResult[PeerGroupsResponse, ListPeerGroupsErrorBody]`
- **Error**: `ListPeerGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PeerGroupsResponse` | `alphaloops/models/peer_groups_response.py` |
| `ListPeerGroupsErrorBody` | `alphaloops/errors/list_peer_groups_error.py` |
| `Error` | `alphaloops/models/error.py` |

