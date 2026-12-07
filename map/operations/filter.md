<!-- Generated file — do not edit; regenerated with the SDK. -->

# Filter — operations

Accessor: `client.filter` · Source: `amazon_guardduty/apis/filter.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.filter.create_filter2

- **Route**: `POST /detector/{DetectorId}/filter`
- **Auth**: `sigv4`
- **Signature**: `def create_filter2(detector_id: str, *, body: DetectorFilterRequest | DetectorFilterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateFilterResponse`
- **Returns (raw)**: `ApiResult[CreateFilterResponse, CreateFilter2ErrorBody]`
- **Error**: `CreateFilter2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFilterRequest` | `amazon_guardduty/models/detector_filter_request.py` |
| `DetectorFilterRequestDict` | `amazon_guardduty/models/detector_filter_request.py` |
| `CreateFilterResponse` | `amazon_guardduty/models/create_filter_response.py` |
| `CreateFilter2ErrorBody` | `amazon_guardduty/errors/create_filter2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.filter.delete_filter2

- **Route**: `DELETE /detector/{DetectorId}/filter/{FilterName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_filter2(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `filter_name`
- **Params**: `detector_id` — path `DetectorId` · `filter_name` — path `FilterName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFilter2ErrorBody]`
- **Error**: `DeleteFilter2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFilter2ErrorBody` | `amazon_guardduty/errors/delete_filter2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.filter.get_filter2

- **Route**: `GET /detector/{DetectorId}/filter/{FilterName}`
- **Auth**: `sigv4`
- **Signature**: `def get_filter2(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `filter_name`
- **Params**: `detector_id` — path `DetectorId` · `filter_name` — path `FilterName`
- **Returns (parsed)**: `GetFilterResponse`
- **Returns (raw)**: `ApiResult[GetFilterResponse, GetFilter2ErrorBody]`
- **Error**: `GetFilter2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFilterResponse` | `amazon_guardduty/models/get_filter_response.py` |
| `GetFilter2ErrorBody` | `amazon_guardduty/errors/get_filter2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.filter.list_filters2

- **Route**: `GET /detector/{DetectorId}/filter`
- **Auth**: `sigv4`
- **Signature**: `def list_filters2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFiltersResponse`
- **Returns (raw)**: `ApiResult[ListFiltersResponse, ListFilters2ErrorBody]`
- **Error**: `ListFilters2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFiltersResponse` | `amazon_guardduty/models/list_filters_response.py` |
| `ListFilters2ErrorBody` | `amazon_guardduty/errors/list_filters2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.filter.update_filter2

- **Route**: `POST /detector/{DetectorId}/filter/{FilterName}`
- **Auth**: `sigv4`
- **Signature**: `def update_filter2(detector_id: str, filter_name: str, *, body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `filter_name`
- **Params**: `detector_id` — path `DetectorId` · `filter_name` — path `FilterName` · `body` — JSON body
- **Returns (parsed)**: `UpdateFilterResponse`
- **Returns (raw)**: `ApiResult[UpdateFilterResponse, UpdateFilter2ErrorBody]`
- **Error**: `UpdateFilter2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFilterRequestUpdateFilter` | `amazon_guardduty/models/detector_filter_request_update_filter.py` |
| `DetectorFilterRequestUpdateFilterDict` | `amazon_guardduty/models/detector_filter_request_update_filter.py` |
| `UpdateFilterResponse` | `amazon_guardduty/models/update_filter_response.py` |
| `UpdateFilter2ErrorBody` | `amazon_guardduty/errors/update_filter2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

