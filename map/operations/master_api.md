<!-- Generated file — do not edit; regenerated with the SDK. -->

# MasterApi — operations

Accessor: `client.master_api` · Source: `amazon_guardduty/apis/master_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.master_api.accept_invitation2

- **Route**: `POST /detector/{DetectorId}/master`
- **Auth**: `sigv4`
- **Signature**: `def accept_invitation2(detector_id: str, *, body: DetectorMasterRequest | DetectorMasterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AcceptInvitation2ErrorBody]`
- **Error**: `AcceptInvitation2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMasterRequest` | `amazon_guardduty/models/detector_master_request.py` |
| `DetectorMasterRequestDict` | `amazon_guardduty/models/detector_master_request.py` |
| `AcceptInvitation2ErrorBody` | `amazon_guardduty/errors/accept_invitation2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.master_api.disassociate_from_master_account2

- **Route**: `POST /detector/{DetectorId}/master/disassociate`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_from_master_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateFromMasterAccount2ErrorBody]`
- **Error**: `DisassociateFromMasterAccount2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateFromMasterAccount2ErrorBody` | `amazon_guardduty/errors/disassociate_from_master_account2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.master_api.get_master_account2

- **Route**: `GET /detector/{DetectorId}/master`
- **Auth**: `sigv4`
- **Signature**: `def get_master_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetMasterAccountResponse`
- **Returns (raw)**: `ApiResult[GetMasterAccountResponse, GetMasterAccount2ErrorBody]`
- **Error**: `GetMasterAccount2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMasterAccountResponse` | `amazon_guardduty/models/get_master_account_response.py` |
| `GetMasterAccount2ErrorBody` | `amazon_guardduty/errors/get_master_account2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

