<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_guardduty/apis/operations.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_coverage_statistics2

- **Route**: `POST /detector/{DetectorId}/coverage/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_coverage_statistics2(detector_id: str, *, body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetCoverageStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetCoverageStatisticsResponse, GetCoverageStatistics2ErrorBody]`
- **Error**: `GetCoverageStatistics2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorCoverageStatisticsRequest` | `amazon_guardduty/models/detector_coverage_statistics_request.py` |
| `DetectorCoverageStatisticsRequestDict` | `amazon_guardduty/models/detector_coverage_statistics_request.py` |
| `GetCoverageStatisticsResponse` | `amazon_guardduty/models/get_coverage_statistics_response.py` |
| `GetCoverageStatistics2ErrorBody` | `amazon_guardduty/errors/get_coverage_statistics2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.get_malware_scan_settings2

- **Route**: `GET /detector/{DetectorId}/malware-scan-settings`
- **Auth**: `sigv4`
- **Signature**: `def get_malware_scan_settings2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetMalwareScanSettingsResponse`
- **Returns (raw)**: `ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettings2ErrorBody]`
- **Error**: `GetMalwareScanSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMalwareScanSettingsResponse` | `amazon_guardduty/models/get_malware_scan_settings_response.py` |
| `GetMalwareScanSettings2ErrorBody` | `amazon_guardduty/errors/get_malware_scan_settings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.get_organization_statistics

- **Route**: `GET /organization/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_organization_statistics(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetOrganizationStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetOrganizationStatisticsResponse, GetOrganizationStatisticsErrorBody]`
- **Error**: `GetOrganizationStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetOrganizationStatisticsResponse` | `amazon_guardduty/models/get_organization_statistics_response.py` |
| `GetOrganizationStatisticsErrorBody` | `amazon_guardduty/errors/get_organization_statistics_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.get_remaining_free_trial_days2

- **Route**: `POST /detector/{DetectorId}/freeTrial/daysRemaining`
- **Auth**: `sigv4`
- **Signature**: `def get_remaining_free_trial_days2(detector_id: str, *, body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetRemainingFreeTrialDaysResponse`
- **Returns (raw)**: `ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDays2ErrorBody]`
- **Error**: `GetRemainingFreeTrialDays2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFreeTrialDaysRemainingRequest` | `amazon_guardduty/models/detector_free_trial_days_remaining_request.py` |
| `DetectorFreeTrialDaysRemainingRequestDict` | `amazon_guardduty/models/detector_free_trial_days_remaining_request.py` |
| `GetRemainingFreeTrialDaysResponse` | `amazon_guardduty/models/get_remaining_free_trial_days_response.py` |
| `GetRemainingFreeTrialDays2ErrorBody` | `amazon_guardduty/errors/get_remaining_free_trial_days2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.get_usage_statistics2

- **Route**: `POST /detector/{DetectorId}/usage/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_usage_statistics2(detector_id: str, *, body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetUsageStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetUsageStatisticsResponse, GetUsageStatistics2ErrorBody]`
- **Error**: `GetUsageStatistics2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorUsageStatisticsRequest` | `amazon_guardduty/models/detector_usage_statistics_request.py` |
| `DetectorUsageStatisticsRequestDict` | `amazon_guardduty/models/detector_usage_statistics_request.py` |
| `GetUsageStatisticsResponse` | `amazon_guardduty/models/get_usage_statistics_response.py` |
| `GetUsageStatistics2ErrorBody` | `amazon_guardduty/errors/get_usage_statistics2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.list_coverage2

- **Route**: `POST /detector/{DetectorId}/coverage`
- **Auth**: `sigv4`
- **Signature**: `def list_coverage2(detector_id: str, *, body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `ListCoverageResponse`
- **Returns (raw)**: `ApiResult[ListCoverageResponse, ListCoverage2ErrorBody]`
- **Error**: `ListCoverage2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorCoverageRequest` | `amazon_guardduty/models/detector_coverage_request.py` |
| `DetectorCoverageRequestDict` | `amazon_guardduty/models/detector_coverage_request.py` |
| `ListCoverageResponse` | `amazon_guardduty/models/list_coverage_response.py` |
| `ListCoverage2ErrorBody` | `amazon_guardduty/errors/list_coverage2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.send_object_malware_scan

- **Route**: `POST /object-malware-scan/send`
- **Auth**: `sigv4`
- **Signature**: `def send_object_malware_scan(*, body: ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SendObjectMalwareScanErrorBody]`
- **Error**: `SendObjectMalwareScanErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ObjectMalwareScanSendRequest` | `amazon_guardduty/models/object_malware_scan_send_request.py` |
| `ObjectMalwareScanSendRequestDict` | `amazon_guardduty/models/object_malware_scan_send_request.py` |
| `SendObjectMalwareScanErrorBody` | `amazon_guardduty/errors/send_object_malware_scan_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.operations.update_malware_scan_settings2

- **Route**: `POST /detector/{DetectorId}/malware-scan-settings`
- **Auth**: `sigv4`
- **Signature**: `def update_malware_scan_settings2(detector_id: str, *, body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMalwareScanSettings2ErrorBody]`
- **Error**: `UpdateMalwareScanSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMalwareScanSettingsResponse` | `amazon_guardduty/models/get_malware_scan_settings_response.py` |
| `GetMalwareScanSettingsResponseDict` | `amazon_guardduty/models/get_malware_scan_settings_response.py` |
| `UpdateMalwareScanSettings2ErrorBody` | `amazon_guardduty/errors/update_malware_scan_settings2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

