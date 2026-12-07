<!-- Generated file — do not edit; regenerated with the SDK. -->

# Detector — operations

Accessor: `client.detector` · Source: `amazon_guardduty/apis/detector.py` · 57 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.detector.accept_administrator_invitation2

- **Route**: `POST /detector/{DetectorId}/administrator`
- **Auth**: `sigv4`
- **Signature**: `def accept_administrator_invitation2(detector_id: str, *, body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AcceptAdministratorInvitation2ErrorBody]`
- **Error**: `AcceptAdministratorInvitation2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorAdministratorRequest` | `amazon_guardduty/models/detector_administrator_request.py` |
| `DetectorAdministratorRequestDict` | `amazon_guardduty/models/detector_administrator_request.py` |
| `AcceptAdministratorInvitation2ErrorBody` | `amazon_guardduty/errors/accept_administrator_invitation2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.accept_invitation

- **Route**: `POST /detector/{DetectorId}/master`
- **Auth**: `sigv4`
- **Signature**: `def accept_invitation(detector_id: str, *, body: DetectorMasterRequest | DetectorMasterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AcceptInvitationErrorBody]`
- **Error**: `AcceptInvitationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMasterRequest` | `amazon_guardduty/models/detector_master_request.py` |
| `DetectorMasterRequestDict` | `amazon_guardduty/models/detector_master_request.py` |
| `AcceptInvitationErrorBody` | `amazon_guardduty/errors/accept_invitation_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.archive_findings

- **Route**: `POST /detector/{DetectorId}/findings/archive`
- **Auth**: `sigv4`
- **Signature**: `def archive_findings(detector_id: str, *, body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArchiveFindingsErrorBody]`
- **Error**: `ArchiveFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsArchiveRequest` | `amazon_guardduty/models/detector_findings_archive_request.py` |
| `DetectorFindingsArchiveRequestDict` | `amazon_guardduty/models/detector_findings_archive_request.py` |
| `ArchiveFindingsErrorBody` | `amazon_guardduty/errors/archive_findings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_detector

- **Route**: `POST /detector`
- **Auth**: `sigv4`
- **Signature**: `def create_detector(*, body: DetectorRequest | DetectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDetectorResponse`
- **Returns (raw)**: `ApiResult[CreateDetectorResponse, CreateDetectorErrorBody]`
- **Error**: `CreateDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorRequest` | `amazon_guardduty/models/detector_request.py` |
| `DetectorRequestDict` | `amazon_guardduty/models/detector_request.py` |
| `CreateDetectorResponse` | `amazon_guardduty/models/create_detector_response.py` |
| `CreateDetectorErrorBody` | `amazon_guardduty/errors/create_detector_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_filter

- **Route**: `POST /detector/{DetectorId}/filter`
- **Auth**: `sigv4`
- **Signature**: `def create_filter(detector_id: str, *, body: DetectorFilterRequest | DetectorFilterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateFilterResponse`
- **Returns (raw)**: `ApiResult[CreateFilterResponse, CreateFilterErrorBody]`
- **Error**: `CreateFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFilterRequest` | `amazon_guardduty/models/detector_filter_request.py` |
| `DetectorFilterRequestDict` | `amazon_guardduty/models/detector_filter_request.py` |
| `CreateFilterResponse` | `amazon_guardduty/models/create_filter_response.py` |
| `CreateFilterErrorBody` | `amazon_guardduty/errors/create_filter_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_ip_set

- **Route**: `POST /detector/{DetectorId}/ipset`
- **Auth**: `sigv4`
- **Signature**: `def create_ip_set(detector_id: str, *, body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateIpSetResponse`
- **Returns (raw)**: `ApiResult[CreateIpSetResponse, CreateIpSetErrorBody]`
- **Error**: `CreateIpSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorIpsetRequest` | `amazon_guardduty/models/detector_ipset_request.py` |
| `DetectorIpsetRequestDict` | `amazon_guardduty/models/detector_ipset_request.py` |
| `CreateIpSetResponse` | `amazon_guardduty/models/create_ip_set_response.py` |
| `CreateIpSetErrorBody` | `amazon_guardduty/errors/create_ip_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_members

- **Route**: `POST /detector/{DetectorId}/member`
- **Auth**: `sigv4`
- **Signature**: `def create_members(detector_id: str, *, body: DetectorMemberRequest | DetectorMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateMembersResponse`
- **Returns (raw)**: `ApiResult[CreateMembersResponse, CreateMembersErrorBody]`
- **Error**: `CreateMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberRequest` | `amazon_guardduty/models/detector_member_request.py` |
| `DetectorMemberRequestDict` | `amazon_guardduty/models/detector_member_request.py` |
| `CreateMembersResponse` | `amazon_guardduty/models/create_members_response.py` |
| `CreateMembersErrorBody` | `amazon_guardduty/errors/create_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_publishing_destination

- **Route**: `POST /detector/{DetectorId}/publishingDestination`
- **Auth**: `sigv4`
- **Signature**: `def create_publishing_destination(detector_id: str, *, body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreatePublishingDestinationResponse`
- **Returns (raw)**: `ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestinationErrorBody]`
- **Error**: `CreatePublishingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorPublishingDestinationRequest` | `amazon_guardduty/models/detector_publishing_destination_request.py` |
| `DetectorPublishingDestinationRequestDict` | `amazon_guardduty/models/detector_publishing_destination_request.py` |
| `CreatePublishingDestinationResponse` | `amazon_guardduty/models/create_publishing_destination_response.py` |
| `CreatePublishingDestinationErrorBody` | `amazon_guardduty/errors/create_publishing_destination_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_sample_findings

- **Route**: `POST /detector/{DetectorId}/findings/create`
- **Auth**: `sigv4`
- **Signature**: `def create_sample_findings(detector_id: str, *, body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]`
- **Error**: `CreateSampleFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsCreateRequest` | `amazon_guardduty/models/detector_findings_create_request.py` |
| `DetectorFindingsCreateRequestDict` | `amazon_guardduty/models/detector_findings_create_request.py` |
| `CreateSampleFindingsErrorBody` | `amazon_guardduty/errors/create_sample_findings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.create_threat_intel_set

- **Route**: `POST /detector/{DetectorId}/threatintelset`
- **Auth**: `sigv4`
- **Signature**: `def create_threat_intel_set(detector_id: str, *, body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreateThreatIntelSetResponse`
- **Returns (raw)**: `ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSetErrorBody]`
- **Error**: `CreateThreatIntelSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorThreatintelsetRequest` | `amazon_guardduty/models/detector_threatintelset_request.py` |
| `DetectorThreatintelsetRequestDict` | `amazon_guardduty/models/detector_threatintelset_request.py` |
| `CreateThreatIntelSetResponse` | `amazon_guardduty/models/create_threat_intel_set_response.py` |
| `CreateThreatIntelSetErrorBody` | `amazon_guardduty/errors/create_threat_intel_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.delete_detector

- **Route**: `DELETE /detector/{DetectorId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_detector(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDetectorErrorBody]`
- **Error**: `DeleteDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDetectorErrorBody` | `amazon_guardduty/errors/delete_detector_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.delete_filter

- **Route**: `DELETE /detector/{DetectorId}/filter/{FilterName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_filter(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `filter_name`
- **Params**: `detector_id` — path `DetectorId` · `filter_name` — path `FilterName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFilterErrorBody]`
- **Error**: `DeleteFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFilterErrorBody` | `amazon_guardduty/errors/delete_filter_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.delete_ip_set

- **Route**: `DELETE /detector/{DetectorId}/ipset/{IpSetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_ip_set(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `ip_set_id`
- **Params**: `detector_id` — path `DetectorId` · `ip_set_id` — path `IpSetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIpSetErrorBody]`
- **Error**: `DeleteIpSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIpSetErrorBody` | `amazon_guardduty/errors/delete_ip_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.delete_members

- **Route**: `POST /detector/{DetectorId}/member/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_members(detector_id: str, *, body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `DeleteMembersResponse`
- **Returns (raw)**: `ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]`
- **Error**: `DeleteMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDeleteRequest` | `amazon_guardduty/models/detector_member_delete_request.py` |
| `DetectorMemberDeleteRequestDict` | `amazon_guardduty/models/detector_member_delete_request.py` |
| `DeleteMembersResponse` | `amazon_guardduty/models/delete_members_response.py` |
| `DeleteMembersErrorBody` | `amazon_guardduty/errors/delete_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.delete_publishing_destination

- **Route**: `DELETE /detector/{DetectorId}/publishingDestination/{DestinationId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_publishing_destination(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `destination_id`
- **Params**: `detector_id` — path `DetectorId` · `destination_id` — path `DestinationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePublishingDestinationErrorBody]`
- **Error**: `DeletePublishingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePublishingDestinationErrorBody` | `amazon_guardduty/errors/delete_publishing_destination_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.delete_threat_intel_set

- **Route**: `DELETE /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_threat_intel_set(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_intel_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_intel_set_id` — path `ThreatIntelSetId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThreatIntelSetErrorBody]`
- **Error**: `DeleteThreatIntelSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThreatIntelSetErrorBody` | `amazon_guardduty/errors/delete_threat_intel_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.describe_malware_scans

- **Route**: `POST /detector/{DetectorId}/malware-scans`
- **Auth**: `sigv4`
- **Signature**: `def describe_malware_scans(detector_id: str, *, body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `DescribeMalwareScansResponse`
- **Returns (raw)**: `ApiResult[DescribeMalwareScansResponse, DescribeMalwareScansErrorBody]`
- **Error**: `DescribeMalwareScansErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMalwareScansRequest` | `amazon_guardduty/models/detector_malware_scans_request.py` |
| `DetectorMalwareScansRequestDict` | `amazon_guardduty/models/detector_malware_scans_request.py` |
| `DescribeMalwareScansResponse` | `amazon_guardduty/models/describe_malware_scans_response.py` |
| `DescribeMalwareScansErrorBody` | `amazon_guardduty/errors/describe_malware_scans_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.describe_organization_configuration2

- **Route**: `GET /detector/{DetectorId}/admin`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_configuration2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeOrganizationConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfiguration2ErrorBody]`
- **Error**: `DescribeOrganizationConfiguration2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeOrganizationConfigurationResponse` | `amazon_guardduty/models/describe_organization_configuration_response.py` |
| `DescribeOrganizationConfiguration2ErrorBody` | `amazon_guardduty/errors/describe_organization_configuration2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.describe_publishing_destination

- **Route**: `GET /detector/{DetectorId}/publishingDestination/{DestinationId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_publishing_destination(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `destination_id`
- **Params**: `detector_id` — path `DetectorId` · `destination_id` — path `DestinationId`
- **Returns (parsed)**: `DescribePublishingDestinationResponse`
- **Returns (raw)**: `ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestinationErrorBody]`
- **Error**: `DescribePublishingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePublishingDestinationResponse` | `amazon_guardduty/models/describe_publishing_destination_response.py` |
| `DescribePublishingDestinationErrorBody` | `amazon_guardduty/errors/describe_publishing_destination_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.disassociate_from_administrator_account2

- **Route**: `POST /detector/{DetectorId}/administrator/disassociate`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_from_administrator_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateFromAdministratorAccount2ErrorBody]`
- **Error**: `DisassociateFromAdministratorAccount2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateFromAdministratorAccount2ErrorBody` | `amazon_guardduty/errors/disassociate_from_administrator_account2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.disassociate_from_master_account

- **Route**: `POST /detector/{DetectorId}/master/disassociate`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_from_master_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]`
- **Error**: `DisassociateFromMasterAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateFromMasterAccountErrorBody` | `amazon_guardduty/errors/disassociate_from_master_account_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.disassociate_members

- **Route**: `POST /detector/{DetectorId}/member/disassociate`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_members(detector_id: str, *, body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `DisassociateMembersResponse`
- **Returns (raw)**: `ApiResult[DisassociateMembersResponse, DisassociateMembersErrorBody]`
- **Error**: `DisassociateMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDisassociateRequest` | `amazon_guardduty/models/detector_member_disassociate_request.py` |
| `DetectorMemberDisassociateRequestDict` | `amazon_guardduty/models/detector_member_disassociate_request.py` |
| `DisassociateMembersResponse` | `amazon_guardduty/models/disassociate_members_response.py` |
| `DisassociateMembersErrorBody` | `amazon_guardduty/errors/disassociate_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_administrator_account2

- **Route**: `GET /detector/{DetectorId}/administrator`
- **Auth**: `sigv4`
- **Signature**: `def get_administrator_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetAdministratorAccountResponse`
- **Returns (raw)**: `ApiResult[GetAdministratorAccountResponse, GetAdministratorAccount2ErrorBody]`
- **Error**: `GetAdministratorAccount2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAdministratorAccountResponse` | `amazon_guardduty/models/get_administrator_account_response.py` |
| `GetAdministratorAccount2ErrorBody` | `amazon_guardduty/errors/get_administrator_account2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_coverage_statistics

- **Route**: `POST /detector/{DetectorId}/coverage/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_coverage_statistics(detector_id: str, *, body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetCoverageStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetCoverageStatisticsResponse, GetCoverageStatisticsErrorBody]`
- **Error**: `GetCoverageStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorCoverageStatisticsRequest` | `amazon_guardduty/models/detector_coverage_statistics_request.py` |
| `DetectorCoverageStatisticsRequestDict` | `amazon_guardduty/models/detector_coverage_statistics_request.py` |
| `GetCoverageStatisticsResponse` | `amazon_guardduty/models/get_coverage_statistics_response.py` |
| `GetCoverageStatisticsErrorBody` | `amazon_guardduty/errors/get_coverage_statistics_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_detector

- **Route**: `GET /detector/{DetectorId}`
- **Auth**: `sigv4`
- **Signature**: `def get_detector(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetDetectorResponse`
- **Returns (raw)**: `ApiResult[GetDetectorResponse, GetDetectorErrorBody]`
- **Error**: `GetDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDetectorResponse` | `amazon_guardduty/models/get_detector_response.py` |
| `GetDetectorErrorBody` | `amazon_guardduty/errors/get_detector_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_filter

- **Route**: `GET /detector/{DetectorId}/filter/{FilterName}`
- **Auth**: `sigv4`
- **Signature**: `def get_filter(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `filter_name`
- **Params**: `detector_id` — path `DetectorId` · `filter_name` — path `FilterName`
- **Returns (parsed)**: `GetFilterResponse`
- **Returns (raw)**: `ApiResult[GetFilterResponse, GetFilterErrorBody]`
- **Error**: `GetFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFilterResponse` | `amazon_guardduty/models/get_filter_response.py` |
| `GetFilterErrorBody` | `amazon_guardduty/errors/get_filter_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_findings

- **Route**: `POST /detector/{DetectorId}/findings/get`
- **Auth**: `sigv4`
- **Signature**: `def get_findings(detector_id: str, *, body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetFindingsResponse`
- **Returns (raw)**: `ApiResult[GetFindingsResponse, GetFindingsErrorBody]`
- **Error**: `GetFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsGetRequest` | `amazon_guardduty/models/detector_findings_get_request.py` |
| `DetectorFindingsGetRequestDict` | `amazon_guardduty/models/detector_findings_get_request.py` |
| `GetFindingsResponse` | `amazon_guardduty/models/get_findings_response.py` |
| `GetFindingsErrorBody` | `amazon_guardduty/errors/get_findings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_findings_statistics

- **Route**: `POST /detector/{DetectorId}/findings/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_findings_statistics(detector_id: str, *, body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetFindingsStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]`
- **Error**: `GetFindingsStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsStatisticsRequest` | `amazon_guardduty/models/detector_findings_statistics_request.py` |
| `DetectorFindingsStatisticsRequestDict` | `amazon_guardduty/models/detector_findings_statistics_request.py` |
| `GetFindingsStatisticsResponse` | `amazon_guardduty/models/get_findings_statistics_response.py` |
| `GetFindingsStatisticsErrorBody` | `amazon_guardduty/errors/get_findings_statistics_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_ip_set

- **Route**: `GET /detector/{DetectorId}/ipset/{IpSetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_ip_set(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `ip_set_id`
- **Params**: `detector_id` — path `DetectorId` · `ip_set_id` — path `IpSetId`
- **Returns (parsed)**: `GetIpSetResponse`
- **Returns (raw)**: `ApiResult[GetIpSetResponse, GetIpSetErrorBody]`
- **Error**: `GetIpSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIpSetResponse` | `amazon_guardduty/models/get_ip_set_response.py` |
| `GetIpSetErrorBody` | `amazon_guardduty/errors/get_ip_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_malware_scan_settings

- **Route**: `GET /detector/{DetectorId}/malware-scan-settings`
- **Auth**: `sigv4`
- **Signature**: `def get_malware_scan_settings(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetMalwareScanSettingsResponse`
- **Returns (raw)**: `ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettingsErrorBody]`
- **Error**: `GetMalwareScanSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMalwareScanSettingsResponse` | `amazon_guardduty/models/get_malware_scan_settings_response.py` |
| `GetMalwareScanSettingsErrorBody` | `amazon_guardduty/errors/get_malware_scan_settings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_master_account

- **Route**: `GET /detector/{DetectorId}/master`
- **Auth**: `sigv4`
- **Signature**: `def get_master_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId`
- **Returns (parsed)**: `GetMasterAccountResponse`
- **Returns (raw)**: `ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]`
- **Error**: `GetMasterAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMasterAccountResponse` | `amazon_guardduty/models/get_master_account_response.py` |
| `GetMasterAccountErrorBody` | `amazon_guardduty/errors/get_master_account_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_member_detectors

- **Route**: `POST /detector/{DetectorId}/member/detector/get`
- **Auth**: `sigv4`
- **Signature**: `def get_member_detectors(detector_id: str, *, body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetMemberDetectorsResponse`
- **Returns (raw)**: `ApiResult[GetMemberDetectorsResponse, GetMemberDetectorsErrorBody]`
- **Error**: `GetMemberDetectorsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDetectorGetRequest` | `amazon_guardduty/models/detector_member_detector_get_request.py` |
| `DetectorMemberDetectorGetRequestDict` | `amazon_guardduty/models/detector_member_detector_get_request.py` |
| `GetMemberDetectorsResponse` | `amazon_guardduty/models/get_member_detectors_response.py` |
| `GetMemberDetectorsErrorBody` | `amazon_guardduty/errors/get_member_detectors_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_members

- **Route**: `POST /detector/{DetectorId}/member/get`
- **Auth**: `sigv4`
- **Signature**: `def get_members(detector_id: str, *, body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetMembersResponse`
- **Returns (raw)**: `ApiResult[GetMembersResponse, GetMembersErrorBody]`
- **Error**: `GetMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberGetRequest` | `amazon_guardduty/models/detector_member_get_request.py` |
| `DetectorMemberGetRequestDict` | `amazon_guardduty/models/detector_member_get_request.py` |
| `GetMembersResponse` | `amazon_guardduty/models/get_members_response.py` |
| `GetMembersErrorBody` | `amazon_guardduty/errors/get_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_remaining_free_trial_days

- **Route**: `POST /detector/{DetectorId}/freeTrial/daysRemaining`
- **Auth**: `sigv4`
- **Signature**: `def get_remaining_free_trial_days(detector_id: str, *, body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetRemainingFreeTrialDaysResponse`
- **Returns (raw)**: `ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDaysErrorBody]`
- **Error**: `GetRemainingFreeTrialDaysErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFreeTrialDaysRemainingRequest` | `amazon_guardduty/models/detector_free_trial_days_remaining_request.py` |
| `DetectorFreeTrialDaysRemainingRequestDict` | `amazon_guardduty/models/detector_free_trial_days_remaining_request.py` |
| `GetRemainingFreeTrialDaysResponse` | `amazon_guardduty/models/get_remaining_free_trial_days_response.py` |
| `GetRemainingFreeTrialDaysErrorBody` | `amazon_guardduty/errors/get_remaining_free_trial_days_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_threat_intel_set

- **Route**: `GET /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}`
- **Auth**: `sigv4`
- **Signature**: `def get_threat_intel_set(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_intel_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_intel_set_id` — path `ThreatIntelSetId`
- **Returns (parsed)**: `GetThreatIntelSetResponse`
- **Returns (raw)**: `ApiResult[GetThreatIntelSetResponse, GetThreatIntelSetErrorBody]`
- **Error**: `GetThreatIntelSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetThreatIntelSetResponse` | `amazon_guardduty/models/get_threat_intel_set_response.py` |
| `GetThreatIntelSetErrorBody` | `amazon_guardduty/errors/get_threat_intel_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.get_usage_statistics

- **Route**: `POST /detector/{DetectorId}/usage/statistics`
- **Auth**: `sigv4`
- **Signature**: `def get_usage_statistics(detector_id: str, *, body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `GetUsageStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]`
- **Error**: `GetUsageStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorUsageStatisticsRequest` | `amazon_guardduty/models/detector_usage_statistics_request.py` |
| `DetectorUsageStatisticsRequestDict` | `amazon_guardduty/models/detector_usage_statistics_request.py` |
| `GetUsageStatisticsResponse` | `amazon_guardduty/models/get_usage_statistics_response.py` |
| `GetUsageStatisticsErrorBody` | `amazon_guardduty/errors/get_usage_statistics_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.invite_members

- **Route**: `POST /detector/{DetectorId}/member/invite`
- **Auth**: `sigv4`
- **Signature**: `def invite_members(detector_id: str, *, body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `InviteMembersResponse`
- **Returns (raw)**: `ApiResult[InviteMembersResponse, InviteMembersErrorBody]`
- **Error**: `InviteMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberInviteRequest` | `amazon_guardduty/models/detector_member_invite_request.py` |
| `DetectorMemberInviteRequestDict` | `amazon_guardduty/models/detector_member_invite_request.py` |
| `InviteMembersResponse` | `amazon_guardduty/models/invite_members_response.py` |
| `InviteMembersErrorBody` | `amazon_guardduty/errors/invite_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_coverage

- **Route**: `POST /detector/{DetectorId}/coverage`
- **Auth**: `sigv4`
- **Signature**: `def list_coverage(detector_id: str, *, body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `ListCoverageResponse`
- **Returns (raw)**: `ApiResult[ListCoverageResponse, ListCoverageErrorBody]`
- **Error**: `ListCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorCoverageRequest` | `amazon_guardduty/models/detector_coverage_request.py` |
| `DetectorCoverageRequestDict` | `amazon_guardduty/models/detector_coverage_request.py` |
| `ListCoverageResponse` | `amazon_guardduty/models/list_coverage_response.py` |
| `ListCoverageErrorBody` | `amazon_guardduty/errors/list_coverage_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_detectors

- **Route**: `GET /detector`
- **Auth**: `sigv4`
- **Signature**: `def list_detectors(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDetectorsResponse`
- **Returns (raw)**: `ApiResult[ListDetectorsResponse, ListDetectorsErrorBody]`
- **Error**: `ListDetectorsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDetectorsResponse` | `amazon_guardduty/models/list_detectors_response.py` |
| `ListDetectorsErrorBody` | `amazon_guardduty/errors/list_detectors_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_filters

- **Route**: `GET /detector/{DetectorId}/filter`
- **Auth**: `sigv4`
- **Signature**: `def list_filters(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFiltersResponse`
- **Returns (raw)**: `ApiResult[ListFiltersResponse, ListFiltersErrorBody]`
- **Error**: `ListFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFiltersResponse` | `amazon_guardduty/models/list_filters_response.py` |
| `ListFiltersErrorBody` | `amazon_guardduty/errors/list_filters_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_findings

- **Route**: `POST /detector/{DetectorId}/findings`
- **Auth**: `sigv4`
- **Signature**: `def list_findings(detector_id: str, *, body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `ListFindingsResponse`
- **Returns (raw)**: `ApiResult[ListFindingsResponse, ListFindingsErrorBody]`
- **Error**: `ListFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsRequest` | `amazon_guardduty/models/detector_findings_request.py` |
| `DetectorFindingsRequestDict` | `amazon_guardduty/models/detector_findings_request.py` |
| `ListFindingsResponse` | `amazon_guardduty/models/list_findings_response.py` |
| `ListFindingsErrorBody` | `amazon_guardduty/errors/list_findings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_ip_sets

- **Route**: `GET /detector/{DetectorId}/ipset`
- **Auth**: `sigv4`
- **Signature**: `def list_ip_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListIpSetsResponse`
- **Returns (raw)**: `ApiResult[ListIpSetsResponse, ListIpSetsErrorBody]`
- **Error**: `ListIpSetsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIpSetsResponse` | `amazon_guardduty/models/list_ip_sets_response.py` |
| `ListIpSetsErrorBody` | `amazon_guardduty/errors/list_ip_sets_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_members

- **Route**: `GET /detector/{DetectorId}/member`
- **Auth**: `sigv4`
- **Signature**: `def list_members(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, only_associated: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `only_associated` — query `onlyAssociated`
- **Returns (parsed)**: `ListMembersResponse`
- **Returns (raw)**: `ApiResult[ListMembersResponse, ListMembersErrorBody]`
- **Error**: `ListMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMembersResponse` | `amazon_guardduty/models/list_members_response.py` |
| `ListMembersErrorBody` | `amazon_guardduty/errors/list_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_publishing_destinations

- **Route**: `GET /detector/{DetectorId}/publishingDestination`
- **Auth**: `sigv4`
- **Signature**: `def list_publishing_destinations(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPublishingDestinationsResponse`
- **Returns (raw)**: `ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinationsErrorBody]`
- **Error**: `ListPublishingDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPublishingDestinationsResponse` | `amazon_guardduty/models/list_publishing_destinations_response.py` |
| `ListPublishingDestinationsErrorBody` | `amazon_guardduty/errors/list_publishing_destinations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.list_threat_intel_sets

- **Route**: `GET /detector/{DetectorId}/threatintelset`
- **Auth**: `sigv4`
- **Signature**: `def list_threat_intel_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListThreatIntelSetsResponse`
- **Returns (raw)**: `ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSetsErrorBody]`
- **Error**: `ListThreatIntelSetsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThreatIntelSetsResponse` | `amazon_guardduty/models/list_threat_intel_sets_response.py` |
| `ListThreatIntelSetsErrorBody` | `amazon_guardduty/errors/list_threat_intel_sets_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.start_monitoring_members

- **Route**: `POST /detector/{DetectorId}/member/start`
- **Auth**: `sigv4`
- **Signature**: `def start_monitoring_members(detector_id: str, *, body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `StartMonitoringMembersResponse`
- **Returns (raw)**: `ApiResult[StartMonitoringMembersResponse, StartMonitoringMembersErrorBody]`
- **Error**: `StartMonitoringMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberStartRequest` | `amazon_guardduty/models/detector_member_start_request.py` |
| `DetectorMemberStartRequestDict` | `amazon_guardduty/models/detector_member_start_request.py` |
| `StartMonitoringMembersResponse` | `amazon_guardduty/models/start_monitoring_members_response.py` |
| `StartMonitoringMembersErrorBody` | `amazon_guardduty/errors/start_monitoring_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.stop_monitoring_members

- **Route**: `POST /detector/{DetectorId}/member/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_monitoring_members(detector_id: str, *, body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `StopMonitoringMembersResponse`
- **Returns (raw)**: `ApiResult[StopMonitoringMembersResponse, StopMonitoringMembersErrorBody]`
- **Error**: `StopMonitoringMembersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberStopRequest` | `amazon_guardduty/models/detector_member_stop_request.py` |
| `DetectorMemberStopRequestDict` | `amazon_guardduty/models/detector_member_stop_request.py` |
| `StopMonitoringMembersResponse` | `amazon_guardduty/models/stop_monitoring_members_response.py` |
| `StopMonitoringMembersErrorBody` | `amazon_guardduty/errors/stop_monitoring_members_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.unarchive_findings

- **Route**: `POST /detector/{DetectorId}/findings/unarchive`
- **Auth**: `sigv4`
- **Signature**: `def unarchive_findings(detector_id: str, *, body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UnarchiveFindingsErrorBody]`
- **Error**: `UnarchiveFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsUnarchiveRequest` | `amazon_guardduty/models/detector_findings_unarchive_request.py` |
| `DetectorFindingsUnarchiveRequestDict` | `amazon_guardduty/models/detector_findings_unarchive_request.py` |
| `UnarchiveFindingsErrorBody` | `amazon_guardduty/errors/unarchive_findings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_detector

- **Route**: `POST /detector/{DetectorId}`
- **Auth**: `sigv4`
- **Signature**: `def update_detector(detector_id: str, *, body: DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDetectorErrorBody]`
- **Error**: `UpdateDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorRequestUpdateDetector` | `amazon_guardduty/models/detector_request_update_detector.py` |
| `DetectorRequestUpdateDetectorDict` | `amazon_guardduty/models/detector_request_update_detector.py` |
| `UpdateDetectorErrorBody` | `amazon_guardduty/errors/update_detector_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_filter

- **Route**: `POST /detector/{DetectorId}/filter/{FilterName}`
- **Auth**: `sigv4`
- **Signature**: `def update_filter(detector_id: str, filter_name: str, *, body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `filter_name`
- **Params**: `detector_id` — path `DetectorId` · `filter_name` — path `FilterName` · `body` — JSON body
- **Returns (parsed)**: `UpdateFilterResponse`
- **Returns (raw)**: `ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]`
- **Error**: `UpdateFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFilterRequestUpdateFilter` | `amazon_guardduty/models/detector_filter_request_update_filter.py` |
| `DetectorFilterRequestUpdateFilterDict` | `amazon_guardduty/models/detector_filter_request_update_filter.py` |
| `UpdateFilterResponse` | `amazon_guardduty/models/update_filter_response.py` |
| `UpdateFilterErrorBody` | `amazon_guardduty/errors/update_filter_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_findings_feedback

- **Route**: `POST /detector/{DetectorId}/findings/feedback`
- **Auth**: `sigv4`
- **Signature**: `def update_findings_feedback(detector_id: str, *, body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFindingsFeedbackErrorBody]`
- **Error**: `UpdateFindingsFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorFindingsFeedbackRequest` | `amazon_guardduty/models/detector_findings_feedback_request.py` |
| `DetectorFindingsFeedbackRequestDict` | `amazon_guardduty/models/detector_findings_feedback_request.py` |
| `UpdateFindingsFeedbackErrorBody` | `amazon_guardduty/errors/update_findings_feedback_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_ip_set

- **Route**: `POST /detector/{DetectorId}/ipset/{IpSetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_ip_set(detector_id: str, ip_set_id: str, *, body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `ip_set_id`
- **Params**: `detector_id` — path `DetectorId` · `ip_set_id` — path `IpSetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateIpSetErrorBody]`
- **Error**: `UpdateIpSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorIpsetRequestUpdateIpSet` | `amazon_guardduty/models/detector_ipset_request_update_ip_set.py` |
| `DetectorIpsetRequestUpdateIpSetDict` | `amazon_guardduty/models/detector_ipset_request_update_ip_set.py` |
| `UpdateIpSetErrorBody` | `amazon_guardduty/errors/update_ip_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_malware_scan_settings

- **Route**: `POST /detector/{DetectorId}/malware-scan-settings`
- **Auth**: `sigv4`
- **Signature**: `def update_malware_scan_settings(detector_id: str, *, body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMalwareScanSettingsErrorBody]`
- **Error**: `UpdateMalwareScanSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMalwareScanSettingsResponse` | `amazon_guardduty/models/get_malware_scan_settings_response.py` |
| `GetMalwareScanSettingsResponseDict` | `amazon_guardduty/models/get_malware_scan_settings_response.py` |
| `UpdateMalwareScanSettingsErrorBody` | `amazon_guardduty/errors/update_malware_scan_settings_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_member_detectors

- **Route**: `POST /detector/{DetectorId}/member/detector/update`
- **Auth**: `sigv4`
- **Signature**: `def update_member_detectors(detector_id: str, *, body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `UpdateMemberDetectorsResponse`
- **Returns (raw)**: `ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectorsErrorBody]`
- **Error**: `UpdateMemberDetectorsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorMemberDetectorUpdateRequest` | `amazon_guardduty/models/detector_member_detector_update_request.py` |
| `DetectorMemberDetectorUpdateRequestDict` | `amazon_guardduty/models/detector_member_detector_update_request.py` |
| `UpdateMemberDetectorsResponse` | `amazon_guardduty/models/update_member_detectors_response.py` |
| `UpdateMemberDetectorsErrorBody` | `amazon_guardduty/errors/update_member_detectors_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_organization_configuration2

- **Route**: `POST /detector/{DetectorId}/admin`
- **Auth**: `sigv4`
- **Signature**: `def update_organization_configuration2(detector_id: str, *, body: DetectorAdminRequest | DetectorAdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateOrganizationConfiguration2ErrorBody]`
- **Error**: `UpdateOrganizationConfiguration2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorAdminRequest` | `amazon_guardduty/models/detector_admin_request.py` |
| `DetectorAdminRequestDict` | `amazon_guardduty/models/detector_admin_request.py` |
| `UpdateOrganizationConfiguration2ErrorBody` | `amazon_guardduty/errors/update_organization_configuration2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_publishing_destination

- **Route**: `POST /detector/{DetectorId}/publishingDestination/{DestinationId}`
- **Auth**: `sigv4`
- **Signature**: `def update_publishing_destination(detector_id: str, destination_id: str, *, body: DetectorPublishingDestinationRequestUpdatePublishingDestination | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `destination_id`
- **Params**: `detector_id` — path `DetectorId` · `destination_id` — path `DestinationId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePublishingDestinationErrorBody]`
- **Error**: `UpdatePublishingDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorPublishingDestinationRequestUpdatePublishingDestination` | `amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py` |
| `DetectorPublishingDestinationRequestUpdatePublishingDestinationDict` | `amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py` |
| `UpdatePublishingDestinationErrorBody` | `amazon_guardduty/errors/update_publishing_destination_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.detector.update_threat_intel_set

- **Route**: `POST /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}`
- **Auth**: `sigv4`
- **Signature**: `def update_threat_intel_set(detector_id: str, threat_intel_set_id: str, *, body: DetectorThreatintelsetRequestUpdateThreatIntelSet | DetectorThreatintelsetRequestUpdateThreatIntelSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `threat_intel_set_id`
- **Params**: `detector_id` — path `DetectorId` · `threat_intel_set_id` — path `ThreatIntelSetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThreatIntelSetErrorBody]`
- **Error**: `UpdateThreatIntelSetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorThreatintelsetRequestUpdateThreatIntelSet` | `amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py` |
| `DetectorThreatintelsetRequestUpdateThreatIntelSetDict` | `amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py` |
| `UpdateThreatIntelSetErrorBody` | `amazon_guardduty/errors/update_threat_intel_set_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

