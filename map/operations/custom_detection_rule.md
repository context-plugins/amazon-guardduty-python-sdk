<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomDetectionRule — operations

Accessor: `client.custom_detection_rule` · Source: `amazon_guardduty/apis/custom_detection_rule.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_detection_rule.create_custom_detection_rule_association

- **Route**: `POST /custom-detection-rule/association`
- **Auth**: `sigv4`
- **Signature**: `def create_custom_detection_rule_association(*, body: CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCustomDetectionRuleAssociationResponse`
- **Returns (raw)**: `ApiResult[CreateCustomDetectionRuleAssociationResponse, CreateCustomDetectionRuleAssociationErrorBody]`
- **Error**: `CreateCustomDetectionRuleAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDetectionRuleAssociationRequest` | `amazon_guardduty/models/custom_detection_rule_association_request.py` |
| `CustomDetectionRuleAssociationRequestDict` | `amazon_guardduty/models/custom_detection_rule_association_request.py` |
| `CreateCustomDetectionRuleAssociationResponse` | `amazon_guardduty/models/create_custom_detection_rule_association_response.py` |
| `CreateCustomDetectionRuleAssociationErrorBody` | `amazon_guardduty/errors/create_custom_detection_rule_association_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_guardduty/models/conflict_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.create_custom_detection_rule_org_configuration

- **Route**: `POST /custom-detection-rule/org-configuration`
- **Auth**: `sigv4`
- **Signature**: `def create_custom_detection_rule_org_configuration(*, body: CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateCustomDetectionRuleOrgConfigurationErrorBody]`
- **Error**: `CreateCustomDetectionRuleOrgConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDetectionRuleOrgConfigurationRequest` | `amazon_guardduty/models/custom_detection_rule_org_configuration_request.py` |
| `CustomDetectionRuleOrgConfigurationRequestDict` | `amazon_guardduty/models/custom_detection_rule_org_configuration_request.py` |
| `CreateCustomDetectionRuleOrgConfigurationErrorBody` | `amazon_guardduty/errors/create_custom_detection_rule_org_configuration_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_guardduty/models/conflict_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.delete_custom_detection_rule_org_configuration

- **Route**: `DELETE /custom-detection-rule/org-configuration/{RuleId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_custom_detection_rule_org_configuration(rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`, `mode`
- **Params**: `rule_id` — path `RuleId` · `mode` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomDetectionRuleOrgConfigurationErrorBody]`
- **Error**: `DeleteCustomDetectionRuleOrgConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeVariantAqzxplOrStr` | `amazon_guardduty/models/enums/mode_variant_aqzxpl.py` |
| `DeleteCustomDetectionRuleOrgConfigurationErrorBody` | `amazon_guardduty/errors/delete_custom_detection_rule_org_configuration_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_guardduty/models/conflict_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.get_custom_detection_rule

- **Route**: `GET /custom-detection-rule/rule/{RuleId}`
- **Auth**: `sigv4`
- **Signature**: `def get_custom_detection_rule(rule_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`
- **Params**: `rule_id` — path `RuleId`
- **Returns (parsed)**: `GetCustomDetectionRuleResponse`
- **Returns (raw)**: `ApiResult[GetCustomDetectionRuleResponse, GetCustomDetectionRuleErrorBody]`
- **Error**: `GetCustomDetectionRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCustomDetectionRuleResponse` | `amazon_guardduty/models/get_custom_detection_rule_response.py` |
| `GetCustomDetectionRuleErrorBody` | `amazon_guardduty/errors/get_custom_detection_rule_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.get_custom_detection_rule_org_configuration

- **Route**: `GET /custom-detection-rule/org-configuration/{RuleId}`
- **Auth**: `sigv4`
- **Signature**: `def get_custom_detection_rule_org_configuration(rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`, `mode`
- **Params**: `rule_id` — path `RuleId` · `mode` — query
- **Returns (parsed)**: `GetCustomDetectionRuleOrgConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetCustomDetectionRuleOrgConfigurationResponse, GetCustomDetectionRuleOrgConfigurationErrorBody]`
- **Error**: `GetCustomDetectionRuleOrgConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeVariantAqzxplOrStr` | `amazon_guardduty/models/enums/mode_variant_aqzxpl.py` |
| `GetCustomDetectionRuleOrgConfigurationResponse` | `amazon_guardduty/models/get_custom_detection_rule_org_configuration_response.py` |
| `GetCustomDetectionRuleOrgConfigurationErrorBody` | `amazon_guardduty/errors/get_custom_detection_rule_org_configuration_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.list_custom_detection_rule_associations

- **Route**: `GET /custom-detection-rule/association`
- **Auth**: `sigv4`
- **Signature**: `def list_custom_detection_rule_associations(*, max_results: int | None = None, next_token: str | None = None, rule_id: str | None = None, mode: ModeVariantAqzxplOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `rule_id` — query `ruleId` · `mode` — query
- **Returns (parsed)**: `ListCustomDetectionRuleAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListCustomDetectionRuleAssociationsResponse, ListCustomDetectionRuleAssociationsErrorBody]`
- **Error**: `ListCustomDetectionRuleAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeVariantAqzxplOrStr` | `amazon_guardduty/models/enums/mode_variant_aqzxpl.py` |
| `ListCustomDetectionRuleAssociationsResponse` | `amazon_guardduty/models/list_custom_detection_rule_associations_response.py` |
| `ListCustomDetectionRuleAssociationsErrorBody` | `amazon_guardduty/errors/list_custom_detection_rule_associations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.list_custom_detection_rule_org_configurations

- **Route**: `GET /custom-detection-rule/org-configuration`
- **Auth**: `sigv4`
- **Signature**: `def list_custom_detection_rule_org_configurations(*, max_results: int | None = None, next_token: str | None = None, status: StatusListCustomDetectionRuleOrgConfigurationsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `status` — query
- **Returns (parsed)**: `ListCustomDetectionRuleOrgConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListCustomDetectionRuleOrgConfigurationsResponse, ListCustomDetectionRuleOrgConfigurationsErrorBody]`
- **Error**: `ListCustomDetectionRuleOrgConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListCustomDetectionRuleOrgConfigurationsOrStr` | `amazon_guardduty/models/enums/status_list_custom_detection_rule_org_configurations.py` |
| `ListCustomDetectionRuleOrgConfigurationsResponse` | `amazon_guardduty/models/list_custom_detection_rule_org_configurations_response.py` |
| `ListCustomDetectionRuleOrgConfigurationsErrorBody` | `amazon_guardduty/errors/list_custom_detection_rule_org_configurations_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.list_custom_detection_rules

- **Route**: `POST /custom-detection-rule/rule`
- **Auth**: `sigv4`
- **Signature**: `def list_custom_detection_rules(*, body: CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCustomDetectionRulesResponse`
- **Returns (raw)**: `ApiResult[ListCustomDetectionRulesResponse, ListCustomDetectionRulesErrorBody]`
- **Error**: `ListCustomDetectionRulesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDetectionRuleRuleRequest` | `amazon_guardduty/models/custom_detection_rule_rule_request.py` |
| `CustomDetectionRuleRuleRequestDict` | `amazon_guardduty/models/custom_detection_rule_rule_request.py` |
| `ListCustomDetectionRulesResponse` | `amazon_guardduty/models/list_custom_detection_rules_response.py` |
| `ListCustomDetectionRulesErrorBody` | `amazon_guardduty/errors/list_custom_detection_rules_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.custom_detection_rule.update_custom_detection_rule_org_configuration

- **Route**: `PUT /custom-detection-rule/org-configuration/{RuleId}`
- **Auth**: `sigv4`
- **Signature**: `def update_custom_detection_rule_org_configuration(rule_id: str, *, body: CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`
- **Params**: `rule_id` — path `RuleId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCustomDetectionRuleOrgConfigurationErrorBody]`
- **Error**: `UpdateCustomDetectionRuleOrgConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration` | `amazon_guardduty/models/custom_detection_rule_org_configuration_request_update_custom_detection_rule_org_configuration.py` |
| `CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict` | `amazon_guardduty/models/custom_detection_rule_org_configuration_request_update_custom_detection_rule_org_configuration.py` |
| `UpdateCustomDetectionRuleOrgConfigurationErrorBody` | `amazon_guardduty/errors/update_custom_detection_rule_org_configuration_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_guardduty/models/conflict_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

