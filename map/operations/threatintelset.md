<!-- Generated file — do not edit; regenerated with the SDK. -->

# Threatintelset — operations

Accessor: `client.threatintelset` · Source: `amazon_guardduty/apis/threatintelset.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.threatintelset.create_threat_intel_set2

- **Route**: `POST /detector/{DetectorId}/threatintelset`
- **Auth**: `sigv4`
- **Signature**: `def create_threat_intel_set2(detector_id: str, *, body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateThreatIntelSetResponse`
- **Returns (raw)**: `ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSet2ErrorBody]`
- **Error**: `CreateThreatIntelSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorThreatintelsetRequest` | `amazon_guardduty/models/detector_threatintelset_request.py` |
| `DetectorThreatintelsetRequestDict` | `amazon_guardduty/models/detector_threatintelset_request.py` |
| `CreateThreatIntelSetResponse` | `amazon_guardduty/models/create_threat_intel_set_response.py` |
| `CreateThreatIntelSet2ErrorBody` | `amazon_guardduty/errors/create_threat_intel_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatintelset.delete_threat_intel_set2

- **Route**: `DELETE /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_threat_intel_set2(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_intel_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_intel_set_id` — path `ThreatIntelSetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThreatIntelSet2ErrorBody]`
- **Error**: `DeleteThreatIntelSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThreatIntelSet2ErrorBody` | `amazon_guardduty/errors/delete_threat_intel_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatintelset.get_threat_intel_set2

- **Route**: `GET /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_threat_intel_set2(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_intel_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_intel_set_id` — path `ThreatIntelSetId`
- **Returns (parsed)**: `GetThreatIntelSetResponse`
- **Returns (raw)**: `ApiResult[GetThreatIntelSetResponse, GetThreatIntelSet2ErrorBody]`
- **Error**: `GetThreatIntelSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetThreatIntelSetResponse` | `amazon_guardduty/models/get_threat_intel_set_response.py` |
| `GetThreatIntelSet2ErrorBody` | `amazon_guardduty/errors/get_threat_intel_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatintelset.list_threat_intel_sets2

- **Route**: `GET /detector/{DetectorId}/threatintelset`
- **Auth**: `sigv4`
- **Signature**: `def list_threat_intel_sets2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListThreatIntelSetsResponse`
- **Returns (raw)**: `ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSets2ErrorBody]`
- **Error**: `ListThreatIntelSets2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThreatIntelSetsResponse` | `amazon_guardduty/models/list_threat_intel_sets_response.py` |
| `ListThreatIntelSets2ErrorBody` | `amazon_guardduty/errors/list_threat_intel_sets2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.threatintelset.update_threat_intel_set2

- **Route**: `POST /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_threat_intel_set2(detector_id: str, threat_intel_set_id: str, *, body: DetectorThreatintelsetRequestUpdateThreatIntelSet | DetectorThreatintelsetRequestUpdateThreatIntelSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_intel_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_intel_set_id` — path `ThreatIntelSetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThreatIntelSet2ErrorBody]`
- **Error**: `UpdateThreatIntelSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorThreatintelsetRequestUpdateThreatIntelSet` | `amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py` |
| `DetectorThreatintelsetRequestUpdateThreatIntelSetDict` | `amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py` |
| `UpdateThreatIntelSet2ErrorBody` | `amazon_guardduty/errors/update_threat_intel_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

