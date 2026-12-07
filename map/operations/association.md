<!-- Generated file — do not edit; regenerated with the SDK. -->

# Association — operations

Accessor: `client.association` · Source: `amazon_guardduty/apis/association.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.association.delete_custom_detection_rule_association

- **Route**: `DELETE /custom-detection-rule/rule/{RuleId}/association/{AssociationId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_custom_detection_rule_association(rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`, `association_id`
- **Params**: `rule_id` — path `RuleId` · `association_id` — path `AssociationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomDetectionRuleAssociationErrorBody]`
- **Error**: `DeleteCustomDetectionRuleAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomDetectionRuleAssociationErrorBody` | `amazon_guardduty/errors/delete_custom_detection_rule_association_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.association.get_custom_detection_rule_association

- **Route**: `GET /custom-detection-rule/rule/{RuleId}/association/{AssociationId}`
- **Auth**: `sigv4`
- **Signature**: `def get_custom_detection_rule_association(rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`, `association_id`
- **Params**: `rule_id` — path `RuleId` · `association_id` — path `AssociationId`
- **Returns (parsed)**: `GetCustomDetectionRuleAssociationResponse`
- **Returns (raw)**: `ApiResult[GetCustomDetectionRuleAssociationResponse, GetCustomDetectionRuleAssociationErrorBody]`
- **Error**: `GetCustomDetectionRuleAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCustomDetectionRuleAssociationResponse` | `amazon_guardduty/models/get_custom_detection_rule_association_response.py` |
| `GetCustomDetectionRuleAssociationErrorBody` | `amazon_guardduty/errors/get_custom_detection_rule_association_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.association.update_custom_detection_rule_association

- **Route**: `PUT /custom-detection-rule/rule/{RuleId}/association/{AssociationId}`
- **Auth**: `sigv4`
- **Signature**: `def update_custom_detection_rule_association(rule_id: str, association_id: str, *, body: CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`, `association_id`
- **Params**: `rule_id` — path `RuleId` · `association_id` — path `AssociationId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCustomDetectionRuleAssociationErrorBody]`
- **Error**: `UpdateCustomDetectionRuleAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomDetectionRuleRuleAssociationRequest` | `amazon_guardduty/models/custom_detection_rule_rule_association_request.py` |
| `CustomDetectionRuleRuleAssociationRequestDict` | `amazon_guardduty/models/custom_detection_rule_rule_association_request.py` |
| `UpdateCustomDetectionRuleAssociationErrorBody` | `amazon_guardduty/errors/update_custom_detection_rule_association_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_guardduty/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_guardduty/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_guardduty/models/conflict_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

