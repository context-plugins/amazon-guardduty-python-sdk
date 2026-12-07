<!-- Generated file — do not edit; regenerated with the SDK. -->

# Findings — operations

Accessor: `client.findings` · Source: `amazon_guardduty/apis/findings.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.findings.archive_findings2

- **Route**: `POST /detector/{DetectorId}/findings/archive`
- **Auth**: `sigv4`
- **Signature**: `def archive_findings2(detector_id: str, *, body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArchiveFindings2ErrorBody]`
- **Error**: `ArchiveFindings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsArchiveRequest` | `amazon_guardduty/models/detector_findings_archive_request.py` |
| `DetectorFindingsArchiveRequestDict` | `amazon_guardduty/models/detector_findings_archive_request.py` |
| `ArchiveFindings2ErrorBody` | `amazon_guardduty/errors/archive_findings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.findings.create_sample_findings2

- **Route**: `POST /detector/{DetectorId}/findings/create`
- **Auth**: `sigv4`
- **Signature**: `def create_sample_findings2(detector_id: str, *, body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateSampleFindings2ErrorBody]`
- **Error**: `CreateSampleFindings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsCreateRequest` | `amazon_guardduty/models/detector_findings_create_request.py` |
| `DetectorFindingsCreateRequestDict` | `amazon_guardduty/models/detector_findings_create_request.py` |
| `CreateSampleFindings2ErrorBody` | `amazon_guardduty/errors/create_sample_findings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.findings.get_findings2

- **Route**: `POST /detector/{DetectorId}/findings/get`
- **Auth**: `sigv4`
- **Signature**: `def get_findings2(detector_id: str, *, body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetFindingsResponse`
- **Returns (raw)**: `ApiResult[GetFindingsResponse, GetFindings2ErrorBody]`
- **Error**: `GetFindings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsGetRequest` | `amazon_guardduty/models/detector_findings_get_request.py` |
| `DetectorFindingsGetRequestDict` | `amazon_guardduty/models/detector_findings_get_request.py` |
| `GetFindingsResponse` | `amazon_guardduty/models/get_findings_response.py` |
| `GetFindings2ErrorBody` | `amazon_guardduty/errors/get_findings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.findings.get_findings_statistics2

- **Route**: `POST /detector/{DetectorId}/findings/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_findings_statistics2(detector_id: str, *, body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetFindingsStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetFindingsStatisticsResponse, GetFindingsStatistics2ErrorBody]`
- **Error**: `GetFindingsStatistics2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsStatisticsRequest` | `amazon_guardduty/models/detector_findings_statistics_request.py` |
| `DetectorFindingsStatisticsRequestDict` | `amazon_guardduty/models/detector_findings_statistics_request.py` |
| `GetFindingsStatisticsResponse` | `amazon_guardduty/models/get_findings_statistics_response.py` |
| `GetFindingsStatistics2ErrorBody` | `amazon_guardduty/errors/get_findings_statistics2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.findings.list_findings2

- **Route**: `POST /detector/{DetectorId}/findings`
- **Auth**: `sigv4`
- **Signature**: `def list_findings2(detector_id: str, *, body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `ListFindingsResponse`
- **Returns (raw)**: `ApiResult[ListFindingsResponse, ListFindings2ErrorBody]`
- **Error**: `ListFindings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsRequest` | `amazon_guardduty/models/detector_findings_request.py` |
| `DetectorFindingsRequestDict` | `amazon_guardduty/models/detector_findings_request.py` |
| `ListFindingsResponse` | `amazon_guardduty/models/list_findings_response.py` |
| `ListFindings2ErrorBody` | `amazon_guardduty/errors/list_findings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.findings.unarchive_findings2

- **Route**: `POST /detector/{DetectorId}/findings/unarchive`
- **Auth**: `sigv4`
- **Signature**: `def unarchive_findings2(detector_id: str, *, body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UnarchiveFindings2ErrorBody]`
- **Error**: `UnarchiveFindings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsUnarchiveRequest` | `amazon_guardduty/models/detector_findings_unarchive_request.py` |
| `DetectorFindingsUnarchiveRequestDict` | `amazon_guardduty/models/detector_findings_unarchive_request.py` |
| `UnarchiveFindings2ErrorBody` | `amazon_guardduty/errors/unarchive_findings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.findings.update_findings_feedback2

- **Route**: `POST /detector/{DetectorId}/findings/feedback`
- **Auth**: `sigv4`
- **Signature**: `def update_findings_feedback2(detector_id: str, *, body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFindingsFeedback2ErrorBody]`
- **Error**: `UpdateFindingsFeedback2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsFeedbackRequest` | `amazon_guardduty/models/detector_findings_feedback_request.py` |
| `DetectorFindingsFeedbackRequestDict` | `amazon_guardduty/models/detector_findings_feedback_request.py` |
| `UpdateFindingsFeedback2ErrorBody` | `amazon_guardduty/errors/update_findings_feedback2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

