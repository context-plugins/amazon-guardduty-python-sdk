<!-- Generated file — do not edit; regenerated with the SDK. -->

# Threatentityset — operations

Accessor: `client.threatentityset` · Source: `amazon_guardduty/apis/threatentityset.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.threatentityset.create_threat_entity_set

- **Route**: `POST /detector/{DetectorId}/threatentityset`
- **Auth**: `sigv4`
- **Signature**: `def create_threat_entity_set(detector_id: str, *, body: DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateThreatEntitySetResponse`
- **Returns (raw)**: `ApiResult[CreateThreatEntitySetResponse, CreateThreatEntitySetErrorBody]`
- **Error**: `CreateThreatEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorThreatentitysetRequest` | `amazon_guardduty/models/detector_threatentityset_request.py` |
| `DetectorThreatentitysetRequestDict` | `amazon_guardduty/models/detector_threatentityset_request.py` |
| `CreateThreatEntitySetResponse` | `amazon_guardduty/models/create_threat_entity_set_response.py` |
| `CreateThreatEntitySetErrorBody` | `amazon_guardduty/errors/create_threat_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatentityset.delete_threat_entity_set

- **Route**: `DELETE /detector/{DetectorId}/threatentityset/{ThreatEntitySetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_threat_entity_set(detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_entity_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_entity_set_id` — path `ThreatEntitySetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThreatEntitySetErrorBody]`
- **Error**: `DeleteThreatEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThreatEntitySetErrorBody` | `amazon_guardduty/errors/delete_threat_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatentityset.get_threat_entity_set

- **Route**: `GET /detector/{DetectorId}/threatentityset/{ThreatEntitySetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_threat_entity_set(detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_entity_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_entity_set_id` — path `ThreatEntitySetId`
- **Returns (parsed)**: `GetThreatEntitySetResponse`
- **Returns (raw)**: `ApiResult[GetThreatEntitySetResponse, GetThreatEntitySetErrorBody]`
- **Error**: `GetThreatEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetThreatEntitySetResponse` | `amazon_guardduty/models/get_threat_entity_set_response.py` |
| `GetThreatEntitySetErrorBody` | `amazon_guardduty/errors/get_threat_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatentityset.list_threat_entity_sets

- **Route**: `GET /detector/{DetectorId}/threatentityset`
- **Auth**: `sigv4`
- **Signature**: `def list_threat_entity_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListThreatEntitySetsResponse`
- **Returns (raw)**: `ApiResult[ListThreatEntitySetsResponse, ListThreatEntitySetsErrorBody]`
- **Error**: `ListThreatEntitySetsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThreatEntitySetsResponse` | `amazon_guardduty/models/list_threat_entity_sets_response.py` |
| `ListThreatEntitySetsErrorBody` | `amazon_guardduty/errors/list_threat_entity_sets_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatentityset.update_threat_entity_set

- **Route**: `POST /detector/{DetectorId}/threatentityset/{ThreatEntitySetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_threat_entity_set(detector_id: str, threat_entity_set_id: str, *, body: DetectorThreatentitysetRequestUpdateThreatEntitySet | DetectorThreatentitysetRequestUpdateThreatEntitySetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_entity_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_entity_set_id` — path `ThreatEntitySetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThreatEntitySetErrorBody]`
- **Error**: `UpdateThreatEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorThreatentitysetRequestUpdateThreatEntitySet` | `amazon_guardduty/models/detector_threatentityset_request_update_threat_entity_set.py` |
| `DetectorThreatentitysetRequestUpdateThreatEntitySetDict` | `amazon_guardduty/models/detector_threatentityset_request_update_threat_entity_set.py` |
| `UpdateThreatEntitySetErrorBody` | `amazon_guardduty/errors/update_threat_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

