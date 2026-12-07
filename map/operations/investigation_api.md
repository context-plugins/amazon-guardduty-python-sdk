<!-- Generated file — do not edit; regenerated with the SDK. -->

# InvestigationApi — operations

Accessor: `client.investigation_api` · Source: `amazon_guardduty/apis/investigation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.investigation_api.create_investigation

- **Route**: `POST /detector/{DetectorId}/investigation`
- **Auth**: `sigv4`
- **Signature**: `def create_investigation(detector_id: str, *, body: DetectorInvestigationRequest | DetectorInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateInvestigationResponse`
- **Returns (raw)**: `ApiResult[CreateInvestigationResponse, CreateInvestigationErrorBody]`
- **Error**: `CreateInvestigationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorInvestigationRequest` | `amazon_guardduty/models/detector_investigation_request.py` |
| `DetectorInvestigationRequestDict` | `amazon_guardduty/models/detector_investigation_request.py` |
| `CreateInvestigationResponse` | `amazon_guardduty/models/create_investigation_response.py` |
| `CreateInvestigationErrorBody` | `amazon_guardduty/errors/create_investigation_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.investigation_api.get_investigation

- **Route**: `GET /detector/{DetectorId}/investigation/{InvestigationId}`
- **Auth**: `sigv4`
- **Signature**: `def get_investigation(detector_id: str, investigation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `investigation_id`
- **Params**: `detector_id` — path `DetectorId` · `investigation_id` — path `InvestigationId`
- **Returns (parsed)**: `GetInvestigationResponse`
- **Returns (raw)**: `ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]`
- **Error**: `GetInvestigationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInvestigationResponse` | `amazon_guardduty/models/get_investigation_response.py` |
| `GetInvestigationErrorBody` | `amazon_guardduty/errors/get_investigation_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.investigation_api.list_investigations

- **Route**: `POST /detector/{DetectorId}/investigation/list`
- **Auth**: `sigv4`
- **Signature**: `def list_investigations(detector_id: str, *, body: DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `ListInvestigationsResponse`
- **Returns (raw)**: `ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]`
- **Error**: `ListInvestigationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorInvestigationListRequest` | `amazon_guardduty/models/detector_investigation_list_request.py` |
| `DetectorInvestigationListRequestDict` | `amazon_guardduty/models/detector_investigation_list_request.py` |
| `ListInvestigationsResponse` | `amazon_guardduty/models/list_investigations_response.py` |
| `ListInvestigationsErrorBody` | `amazon_guardduty/errors/list_investigations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

