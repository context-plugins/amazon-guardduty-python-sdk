<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ipset — operations

Accessor: `client.ipset` · Source: `amazon_guardduty/apis/ipset.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipset.create_ip_set2

- **Route**: `POST /detector/{DetectorId}/ipset`
- **Auth**: `sigv4`
- **Signature**: `def create_ip_set2(detector_id: str, *, body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateIpSetResponse`
- **Returns (raw)**: `ApiResult[CreateIpSetResponse, CreateIpSet2ErrorBody]`
- **Error**: `CreateIpSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorIpsetRequest` | `amazon_guardduty/models/detector_ipset_request.py` |
| `DetectorIpsetRequestDict` | `amazon_guardduty/models/detector_ipset_request.py` |
| `CreateIpSetResponse` | `amazon_guardduty/models/create_ip_set_response.py` |
| `CreateIpSet2ErrorBody` | `amazon_guardduty/errors/create_ip_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.ipset.delete_ip_set2

- **Route**: `DELETE /detector/{DetectorId}/ipset/{IpSetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_ip_set2(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `ip_set_id`
- **Params**: `detector_id` — path `DetectorId` · `ip_set_id` — path `IpSetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIpSet2ErrorBody]`
- **Error**: `DeleteIpSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIpSet2ErrorBody` | `amazon_guardduty/errors/delete_ip_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.ipset.get_ip_set2

- **Route**: `GET /detector/{DetectorId}/ipset/{IpSetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_ip_set2(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `ip_set_id`
- **Params**: `detector_id` — path `DetectorId` · `ip_set_id` — path `IpSetId`
- **Returns (parsed)**: `GetIpSetResponse`
- **Returns (raw)**: `ApiResult[GetIpSetResponse, GetIpSet2ErrorBody]`
- **Error**: `GetIpSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIpSetResponse` | `amazon_guardduty/models/get_ip_set_response.py` |
| `GetIpSet2ErrorBody` | `amazon_guardduty/errors/get_ip_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.ipset.list_ip_sets2

- **Route**: `GET /detector/{DetectorId}/ipset`
- **Auth**: `sigv4`
- **Signature**: `def list_ip_sets2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListIpSetsResponse`
- **Returns (raw)**: `ApiResult[ListIpSetsResponse, ListIpSets2ErrorBody]`
- **Error**: `ListIpSets2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIpSetsResponse` | `amazon_guardduty/models/list_ip_sets_response.py` |
| `ListIpSets2ErrorBody` | `amazon_guardduty/errors/list_ip_sets2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.ipset.update_ip_set2

- **Route**: `POST /detector/{DetectorId}/ipset/{IpSetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_ip_set2(detector_id: str, ip_set_id: str, *, body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `ip_set_id`
- **Params**: `detector_id` — path `DetectorId` · `ip_set_id` — path `IpSetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateIpSet2ErrorBody]`
- **Error**: `UpdateIpSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorIpsetRequestUpdateIpSet` | `amazon_guardduty/models/detector_ipset_request_update_ip_set.py` |
| `DetectorIpsetRequestUpdateIpSetDict` | `amazon_guardduty/models/detector_ipset_request_update_ip_set.py` |
| `UpdateIpSet2ErrorBody` | `amazon_guardduty/errors/update_ip_set2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

