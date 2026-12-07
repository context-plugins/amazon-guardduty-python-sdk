<!-- Generated file — do not edit; regenerated with the SDK. -->

# Admin — operations

Accessor: `client.admin` · Source: `amazon_guardduty/apis/admin.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.admin.describe_organization_configuration

- **Route**: `GET /detector/{DetectorId}/admin`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_configuration(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeOrganizationConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]`
- **Error**: `DescribeOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeOrganizationConfigurationResponse` | `amazon_guardduty/models/describe_organization_configuration_response.py` |
| `DescribeOrganizationConfigurationErrorBody` | `amazon_guardduty/errors/describe_organization_configuration_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.admin.disable_organization_admin_account

- **Route**: `POST /admin/disable`
- **Auth**: `sigv4`
- **Signature**: `def disable_organization_admin_account(*, body: AdminDisableRequest | AdminDisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]`
- **Error**: `DisableOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdminDisableRequest` | `amazon_guardduty/models/admin_disable_request.py` |
| `AdminDisableRequestDict` | `amazon_guardduty/models/admin_disable_request.py` |
| `DisableOrganizationAdminAccountErrorBody` | `amazon_guardduty/errors/disable_organization_admin_account_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.admin.enable_organization_admin_account

- **Route**: `POST /admin/enable`
- **Auth**: `sigv4`
- **Signature**: `def enable_organization_admin_account(*, body: AdminEnableRequest | AdminEnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]`
- **Error**: `EnableOrganizationAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdminEnableRequest` | `amazon_guardduty/models/admin_enable_request.py` |
| `AdminEnableRequestDict` | `amazon_guardduty/models/admin_enable_request.py` |
| `EnableOrganizationAdminAccountErrorBody` | `amazon_guardduty/errors/enable_organization_admin_account_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.admin.list_organization_admin_accounts

- **Route**: `GET /admin`
- **Auth**: `sigv4`
- **Signature**: `def list_organization_admin_accounts(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListOrganizationAdminAccountsResponse`
- **Returns (raw)**: `ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]`
- **Error**: `ListOrganizationAdminAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListOrganizationAdminAccountsResponse` | `amazon_guardduty/models/list_organization_admin_accounts_response.py` |
| `ListOrganizationAdminAccountsErrorBody` | `amazon_guardduty/errors/list_organization_admin_accounts_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.admin.update_organization_configuration

- **Route**: `POST /detector/{DetectorId}/admin`
- **Auth**: `sigv4`
- **Signature**: `def update_organization_configuration(detector_id: str, *, body: DetectorAdminRequest | DetectorAdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]`
- **Error**: `UpdateOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorAdminRequest` | `amazon_guardduty/models/detector_admin_request.py` |
| `DetectorAdminRequestDict` | `amazon_guardduty/models/detector_admin_request.py` |
| `UpdateOrganizationConfigurationErrorBody` | `amazon_guardduty/errors/update_organization_configuration_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

