<!-- Generated file — do not edit; regenerated with the SDK. -->

# AdministratorApi — operations

Accessor: `client.administrator_api` · Source: `amazon_guardduty/apis/administrator_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.administrator_api.accept_administrator_invitation

- **Route**: `POST /detector/{DetectorId}/administrator`
- **Auth**: `sigv4`
- **Signature**: `def accept_administrator_invitation(detector_id: str, *, body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AcceptAdministratorInvitationErrorBody]`
- **Error**: `AcceptAdministratorInvitationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorAdministratorRequest` | `amazon_guardduty/models/detector_administrator_request.py` |
| `DetectorAdministratorRequestDict` | `amazon_guardduty/models/detector_administrator_request.py` |
| `AcceptAdministratorInvitationErrorBody` | `amazon_guardduty/errors/accept_administrator_invitation_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.administrator_api.disassociate_from_administrator_account

- **Route**: `POST /detector/{DetectorId}/administrator/disassociate`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_from_administrator_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]`
- **Error**: `DisassociateFromAdministratorAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateFromAdministratorAccountErrorBody` | `amazon_guardduty/errors/disassociate_from_administrator_account_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.administrator_api.get_administrator_account

- **Route**: `GET /detector/{DetectorId}/administrator`
- **Auth**: `sigv4`
- **Signature**: `def get_administrator_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetAdministratorAccountResponse`
- **Returns (raw)**: `ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]`
- **Error**: `GetAdministratorAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAdministratorAccountResponse` | `amazon_guardduty/models/get_administrator_account_response.py` |
| `GetAdministratorAccountErrorBody` | `amazon_guardduty/errors/get_administrator_account_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

