<!-- Generated file — do not edit; regenerated with the SDK. -->

# Trustedentityset — operations

Accessor: `client.trustedentityset` · Source: `amazon_guardduty/apis/trustedentityset.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trustedentityset.create_trusted_entity_set

- **Route**: `POST /detector/{DetectorId}/trustedentityset`
- **Auth**: `sigv4`
- **Signature**: `def create_trusted_entity_set(detector_id: str, *, body: DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateTrustedEntitySetResponse`
- **Returns (raw)**: `ApiResult[CreateTrustedEntitySetResponse, CreateTrustedEntitySetErrorBody]`
- **Error**: `CreateTrustedEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorTrustedentitysetRequest` | `amazon_guardduty/models/detector_trustedentityset_request.py` |
| `DetectorTrustedentitysetRequestDict` | `amazon_guardduty/models/detector_trustedentityset_request.py` |
| `CreateTrustedEntitySetResponse` | `amazon_guardduty/models/create_trusted_entity_set_response.py` |
| `CreateTrustedEntitySetErrorBody` | `amazon_guardduty/errors/create_trusted_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.trustedentityset.delete_trusted_entity_set

- **Route**: `DELETE /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_trusted_entity_set(detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `trusted_entity_set_id`
- **Params**: `detector_id` — path `DetectorId` · `trusted_entity_set_id` — path `TrustedEntitySetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTrustedEntitySetErrorBody]`
- **Error**: `DeleteTrustedEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTrustedEntitySetErrorBody` | `amazon_guardduty/errors/delete_trusted_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.trustedentityset.get_trusted_entity_set

- **Route**: `GET /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_trusted_entity_set(detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `trusted_entity_set_id`
- **Params**: `detector_id` — path `DetectorId` · `trusted_entity_set_id` — path `TrustedEntitySetId`
- **Returns (parsed)**: `GetTrustedEntitySetResponse`
- **Returns (raw)**: `ApiResult[GetTrustedEntitySetResponse, GetTrustedEntitySetErrorBody]`
- **Error**: `GetTrustedEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTrustedEntitySetResponse` | `amazon_guardduty/models/get_trusted_entity_set_response.py` |
| `GetTrustedEntitySetErrorBody` | `amazon_guardduty/errors/get_trusted_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.trustedentityset.list_trusted_entity_sets

- **Route**: `GET /detector/{DetectorId}/trustedentityset`
- **Auth**: `sigv4`
- **Signature**: `def list_trusted_entity_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListTrustedEntitySetsResponse`
- **Returns (raw)**: `ApiResult[ListTrustedEntitySetsResponse, ListTrustedEntitySetsErrorBody]`
- **Error**: `ListTrustedEntitySetsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTrustedEntitySetsResponse` | `amazon_guardduty/models/list_trusted_entity_sets_response.py` |
| `ListTrustedEntitySetsErrorBody` | `amazon_guardduty/errors/list_trusted_entity_sets_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.trustedentityset.update_trusted_entity_set

- **Route**: `POST /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_trusted_entity_set(detector_id: str, trusted_entity_set_id: str, *, body: DetectorTrustedentitysetRequestUpdateTrustedEntitySet | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `trusted_entity_set_id`
- **Params**: `detector_id` — path `DetectorId` · `trusted_entity_set_id` — path `TrustedEntitySetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateTrustedEntitySetErrorBody]`
- **Error**: `UpdateTrustedEntitySetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorTrustedentitysetRequestUpdateTrustedEntitySet` | `amazon_guardduty/models/detector_trustedentityset_request_update_trusted_entity_set.py` |
| `DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict` | `amazon_guardduty/models/detector_trustedentityset_request_update_trusted_entity_set.py` |
| `UpdateTrustedEntitySetErrorBody` | `amazon_guardduty/errors/update_trusted_entity_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

