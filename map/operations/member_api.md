<!-- Generated file — do not edit; regenerated with the SDK. -->

# MemberApi — operations

Accessor: `client.member_api` · Source: `amazon_guardduty/apis/member_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.member_api.create_members2

- **Route**: `POST /detector/{DetectorId}/member`
- **Auth**: `sigv4`
- **Signature**: `def create_members2(detector_id: str, *, body: DetectorMemberRequest | DetectorMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateMembersResponse`
- **Returns (raw)**: `ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]`
- **Error**: `CreateMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberRequest` | `amazon_guardduty/models/detector_member_request.py` |
| `DetectorMemberRequestDict` | `amazon_guardduty/models/detector_member_request.py` |
| `CreateMembersResponse` | `amazon_guardduty/models/create_members_response.py` |
| `CreateMembers2ErrorBody` | `amazon_guardduty/errors/create_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.delete_members2

- **Route**: `POST /detector/{DetectorId}/member/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_members2(detector_id: str, *, body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `DeleteMembersResponse`
- **Returns (raw)**: `ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]`
- **Error**: `DeleteMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDeleteRequest` | `amazon_guardduty/models/detector_member_delete_request.py` |
| `DetectorMemberDeleteRequestDict` | `amazon_guardduty/models/detector_member_delete_request.py` |
| `DeleteMembersResponse` | `amazon_guardduty/models/delete_members_response.py` |
| `DeleteMembers2ErrorBody` | `amazon_guardduty/errors/delete_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.disassociate_members2

- **Route**: `POST /detector/{DetectorId}/member/disassociate`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_members2(detector_id: str, *, body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `DisassociateMembersResponse`
- **Returns (raw)**: `ApiResult[DisassociateMembersResponse, DisassociateMembers2ErrorBody]`
- **Error**: `DisassociateMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDisassociateRequest` | `amazon_guardduty/models/detector_member_disassociate_request.py` |
| `DetectorMemberDisassociateRequestDict` | `amazon_guardduty/models/detector_member_disassociate_request.py` |
| `DisassociateMembersResponse` | `amazon_guardduty/models/disassociate_members_response.py` |
| `DisassociateMembers2ErrorBody` | `amazon_guardduty/errors/disassociate_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.get_member_detectors2

- **Route**: `POST /detector/{DetectorId}/member/detector/get`
- **Auth**: `sigv4`
- **Signature**: `def get_member_detectors2(detector_id: str, *, body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetMemberDetectorsResponse`
- **Returns (raw)**: `ApiResult[GetMemberDetectorsResponse, GetMemberDetectors2ErrorBody]`
- **Error**: `GetMemberDetectors2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDetectorGetRequest` | `amazon_guardduty/models/detector_member_detector_get_request.py` |
| `DetectorMemberDetectorGetRequestDict` | `amazon_guardduty/models/detector_member_detector_get_request.py` |
| `GetMemberDetectorsResponse` | `amazon_guardduty/models/get_member_detectors_response.py` |
| `GetMemberDetectors2ErrorBody` | `amazon_guardduty/errors/get_member_detectors2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.get_members2

- **Route**: `POST /detector/{DetectorId}/member/get`
- **Auth**: `sigv4`
- **Signature**: `def get_members2(detector_id: str, *, body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetMembersResponse`
- **Returns (raw)**: `ApiResult[GetMembersResponse, GetMembers2ErrorBody]`
- **Error**: `GetMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberGetRequest` | `amazon_guardduty/models/detector_member_get_request.py` |
| `DetectorMemberGetRequestDict` | `amazon_guardduty/models/detector_member_get_request.py` |
| `GetMembersResponse` | `amazon_guardduty/models/get_members_response.py` |
| `GetMembers2ErrorBody` | `amazon_guardduty/errors/get_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.invite_members2

- **Route**: `POST /detector/{DetectorId}/member/invite`
- **Auth**: `sigv4`
- **Signature**: `def invite_members2(detector_id: str, *, body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `InviteMembersResponse`
- **Returns (raw)**: `ApiResult[InviteMembersResponse, InviteMembers2ErrorBody]`
- **Error**: `InviteMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberInviteRequest` | `amazon_guardduty/models/detector_member_invite_request.py` |
| `DetectorMemberInviteRequestDict` | `amazon_guardduty/models/detector_member_invite_request.py` |
| `InviteMembersResponse` | `amazon_guardduty/models/invite_members_response.py` |
| `InviteMembers2ErrorBody` | `amazon_guardduty/errors/invite_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.list_members2

- **Route**: `GET /detector/{DetectorId}/member`
- **Auth**: `sigv4`
- **Signature**: `def list_members2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, only_associated: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `only_associated` — query `onlyAssociated`
- **Returns (parsed)**: `ListMembersResponse`
- **Returns (raw)**: `ApiResult[ListMembersResponse, ListMembers2ErrorBody]`
- **Error**: `ListMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMembersResponse` | `amazon_guardduty/models/list_members_response.py` |
| `ListMembers2ErrorBody` | `amazon_guardduty/errors/list_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.start_monitoring_members2

- **Route**: `POST /detector/{DetectorId}/member/start`
- **Auth**: `sigv4`
- **Signature**: `def start_monitoring_members2(detector_id: str, *, body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `StartMonitoringMembersResponse`
- **Returns (raw)**: `ApiResult[StartMonitoringMembersResponse, StartMonitoringMembers2ErrorBody]`
- **Error**: `StartMonitoringMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberStartRequest` | `amazon_guardduty/models/detector_member_start_request.py` |
| `DetectorMemberStartRequestDict` | `amazon_guardduty/models/detector_member_start_request.py` |
| `StartMonitoringMembersResponse` | `amazon_guardduty/models/start_monitoring_members_response.py` |
| `StartMonitoringMembers2ErrorBody` | `amazon_guardduty/errors/start_monitoring_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.stop_monitoring_members2

- **Route**: `POST /detector/{DetectorId}/member/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_monitoring_members2(detector_id: str, *, body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `StopMonitoringMembersResponse`
- **Returns (raw)**: `ApiResult[StopMonitoringMembersResponse, StopMonitoringMembers2ErrorBody]`
- **Error**: `StopMonitoringMembers2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberStopRequest` | `amazon_guardduty/models/detector_member_stop_request.py` |
| `DetectorMemberStopRequestDict` | `amazon_guardduty/models/detector_member_stop_request.py` |
| `StopMonitoringMembersResponse` | `amazon_guardduty/models/stop_monitoring_members_response.py` |
| `StopMonitoringMembers2ErrorBody` | `amazon_guardduty/errors/stop_monitoring_members2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.member_api.update_member_detectors2

- **Route**: `POST /detector/{DetectorId}/member/detector/update`
- **Auth**: `sigv4`
- **Signature**: `def update_member_detectors2(detector_id: str, *, body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `UpdateMemberDetectorsResponse`
- **Returns (raw)**: `ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectors2ErrorBody]`
- **Error**: `UpdateMemberDetectors2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDetectorUpdateRequest` | `amazon_guardduty/models/detector_member_detector_update_request.py` |
| `DetectorMemberDetectorUpdateRequestDict` | `amazon_guardduty/models/detector_member_detector_update_request.py` |
| `UpdateMemberDetectorsResponse` | `amazon_guardduty/models/update_member_detectors_response.py` |
| `UpdateMemberDetectors2ErrorBody` | `amazon_guardduty/errors/update_member_detectors2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

