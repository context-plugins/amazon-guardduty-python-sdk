<!-- Generated file — do not edit; regenerated with the SDK. -->

# InvitationApi — operations

Accessor: `client.invitation_api` · Source: `amazon_guardduty/apis/invitation_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.invitation_api.decline_invitations

- **Route**: `POST /invitation/decline`
- **Auth**: `sigv4`
- **Signature**: `def decline_invitations(*, body: InvitationDeclineRequest | InvitationDeclineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeclineInvitationsResponse`
- **Returns (raw)**: `ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]`
- **Error**: `DeclineInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationDeclineRequest` | `amazon_guardduty/models/invitation_decline_request.py` |
| `InvitationDeclineRequestDict` | `amazon_guardduty/models/invitation_decline_request.py` |
| `DeclineInvitationsResponse` | `amazon_guardduty/models/decline_invitations_response.py` |
| `DeclineInvitationsErrorBody` | `amazon_guardduty/errors/decline_invitations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.invitation_api.delete_invitations

- **Route**: `POST /invitation/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_invitations(*, body: InvitationDeleteRequest | InvitationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteInvitationsResponse`
- **Returns (raw)**: `ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]`
- **Error**: `DeleteInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvitationDeleteRequest` | `amazon_guardduty/models/invitation_delete_request.py` |
| `InvitationDeleteRequestDict` | `amazon_guardduty/models/invitation_delete_request.py` |
| `DeleteInvitationsResponse` | `amazon_guardduty/models/delete_invitations_response.py` |
| `DeleteInvitationsErrorBody` | `amazon_guardduty/errors/delete_invitations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.invitation_api.get_invitations_count

- **Route**: `GET /invitation/count`
- **Auth**: `sigv4`
- **Signature**: `def get_invitations_count(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetInvitationsCountResponse`
- **Returns (raw)**: `ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]`
- **Error**: `GetInvitationsCountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInvitationsCountResponse` | `amazon_guardduty/models/get_invitations_count_response.py` |
| `GetInvitationsCountErrorBody` | `amazon_guardduty/errors/get_invitations_count_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.invitation_api.list_invitations

- **Route**: `GET /invitation`
- **Auth**: `sigv4`
- **Signature**: `def list_invitations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListInvitationsResponse`
- **Returns (raw)**: `ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]`
- **Error**: `ListInvitationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInvitationsResponse` | `amazon_guardduty/models/list_invitations_response.py` |
| `ListInvitationsErrorBody` | `amazon_guardduty/errors/list_invitations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

