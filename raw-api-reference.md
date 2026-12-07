# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonGuarddutyClient](amazon_guardduty/client.py)

## Admin

> Source: [Admin](amazon_guardduty/apis/admin.py)

<details>
<summary><code>def describe_organization_configuration(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the account selected as the delegated administrator for GuardDuty. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.describe_organization_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.describe_organization_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID of the delegated administrator for which you need to retrieve the information. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DescribeOrganizationConfigurationResponse](amazon_guardduty/models/describe_organization_configuration_response.py), [DescribeOrganizationConfigurationErrorBody](amazon_guardduty/errors/describe_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOrganizationConfigurationResponse](amazon_guardduty/models/describe_organization_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOrganizationConfigurationErrorBody](amazon_guardduty/errors/describe_organization_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_organization_admin_account(*, body: AdminDisableRequest | AdminDisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the existing GuardDuty delegated administrator of the organization. Only the organization's management account can run this API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.disable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.disable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AdminDisableRequest](amazon_guardduty/models/admin_disable_request.py) \| [AdminDisableRequestDict](amazon_guardduty/models/admin_disable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DisableOrganizationAdminAccountErrorBody](amazon_guardduty/errors/disable_organization_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisableOrganizationAdminAccountErrorBody](amazon_guardduty/errors/disable_organization_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_organization_admin_account(*, body: AdminEnableRequest | AdminEnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator. Only the organization's management account can run this API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.enable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationAdminAccountErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.enable_organization_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableOrganizationAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AdminEnableRequest](amazon_guardduty/models/admin_enable_request.py) \| [AdminEnableRequestDict](amazon_guardduty/models/admin_enable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [EnableOrganizationAdminAccountErrorBody](amazon_guardduty/errors/enable_organization_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[EnableOrganizationAdminAccountErrorBody](amazon_guardduty/errors/enable_organization_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_organization_admin_accounts(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the accounts designated as GuardDuty delegated administrators. Only the organization's management account can run this API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.list_organization_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationAdminAccountsErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.list_organization_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOrganizationAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOrganizationAdminAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListOrganizationAdminAccountsResponse](amazon_guardduty/models/list_organization_admin_accounts_response.py), [ListOrganizationAdminAccountsErrorBody](amazon_guardduty/errors/list_organization_admin_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOrganizationAdminAccountsResponse](amazon_guardduty/models/list_organization_admin_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOrganizationAdminAccountsErrorBody](amazon_guardduty/errors/list_organization_admin_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_organization_configuration(detector_id: str, *, body: DetectorAdminRequest | DetectorAdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures the delegated administrator account with the provided values. You must provide a value for either autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see Runtime Monitoring. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.admin.with_raw_response.update_organization_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.admin.with_raw_response.update_organization_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that configures the delegated administrator. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorAdminRequest](amazon_guardduty/models/detector_admin_request.py) \| [DetectorAdminRequestDict](amazon_guardduty/models/detector_admin_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateOrganizationConfigurationErrorBody](amazon_guardduty/errors/update_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateOrganizationConfigurationErrorBody](amazon_guardduty/errors/update_organization_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AdministratorApi

> Source: [AdministratorApi](amazon_guardduty/apis/administrator_api.py)

<details>
<summary><code>def accept_administrator_invitation(detector_id: str, *, body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AcceptAdministratorInvitationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that sent the invitation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.administrator_api.with_raw_response.accept_administrator_invitation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptAdministratorInvitationErrorBody
```

**Async**

```python
result = await async_client.administrator_api.with_raw_response.accept_administrator_invitation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptAdministratorInvitationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>body</code> | <code>[DetectorAdministratorRequest](amazon_guardduty/models/detector_administrator_request.py) \| [DetectorAdministratorRequestDict](amazon_guardduty/models/detector_administrator_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [AcceptAdministratorInvitationErrorBody](amazon_guardduty/errors/accept_administrator_invitation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AcceptAdministratorInvitationErrorBody](amazon_guardduty/errors/accept_administrator_invitation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_from_administrator_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the current GuardDuty member account from its administrator account. When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to disable GuardDuty in a member account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.administrator_api.with_raw_response.disassociate_from_administrator_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromAdministratorAccountErrorBody
```

**Async**

```python
result = await async_client.administrator_api.with_raw_response.disassociate_from_administrator_account(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromAdministratorAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateFromAdministratorAccountErrorBody](amazon_guardduty/errors/disassociate_from_administrator_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateFromAdministratorAccountErrorBody](amazon_guardduty/errors/disassociate_from_administrator_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_administrator_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details of the GuardDuty administrator account associated with the current GuardDuty member account. Based on the type of account that runs this API, the following list shows how the API behavior varies: When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a member account runs this API, it will return the details of the GuardDuty administrator account that is associated with this calling member account. When an individual account (not associated with an organization) runs this API, it will return success (HTTP 200) but no content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.administrator_api.with_raw_response.get_administrator_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdministratorAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdministratorAccountErrorBody
```

**Async**

```python
result = await async_client.administrator_api.with_raw_response.get_administrator_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdministratorAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdministratorAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetAdministratorAccountResponse](amazon_guardduty/models/get_administrator_account_response.py), [GetAdministratorAccountErrorBody](amazon_guardduty/errors/get_administrator_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAdministratorAccountResponse](amazon_guardduty/models/get_administrator_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAdministratorAccountErrorBody](amazon_guardduty/errors/get_administrator_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Association

> Source: [Association](amazon_guardduty/apis/association.py)

<details>
<summary><code>def delete_custom_detection_rule_association(rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCustomDetectionRuleAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables a custom detection rule by deleting its association. This operation is idempotent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.association.with_raw_response.delete_custom_detection_rule_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomDetectionRuleAssociationErrorBody
```

**Async**

```python
result = await async_client.association.with_raw_response.delete_custom_detection_rule_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomDetectionRuleAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>association_id</code> | <code>str</code> | The unique identifier for the association to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/delete_custom_detection_rule_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/delete_custom_detection_rule_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_detection_rule_association(rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCustomDetectionRuleAssociationResponse, GetCustomDetectionRuleAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for a custom detection rule association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.association.with_raw_response.get_custom_detection_rule_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDetectionRuleAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDetectionRuleAssociationErrorBody
```

**Async**

```python
result = await async_client.association.with_raw_response.get_custom_detection_rule_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDetectionRuleAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDetectionRuleAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>association_id</code> | <code>str</code> | The unique identifier for the association. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetCustomDetectionRuleAssociationResponse](amazon_guardduty/models/get_custom_detection_rule_association_response.py), [GetCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/get_custom_detection_rule_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCustomDetectionRuleAssociationResponse](amazon_guardduty/models/get_custom_detection_rule_association_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/get_custom_detection_rule_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_detection_rule_association(rule_id: str, association_id: str, *, body: CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateCustomDetectionRuleAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the mode of an existing custom detection rule association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.association.with_raw_response.update_custom_detection_rule_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomDetectionRuleAssociationErrorBody
```

**Async**

```python
result = await async_client.association.with_raw_response.update_custom_detection_rule_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomDetectionRuleAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>association_id</code> | <code>str</code> | The unique identifier for the association to update. |
| <code>body</code> | <code>[CustomDetectionRuleRuleAssociationRequest](amazon_guardduty/models/custom_detection_rule_rule_association_request.py) \| [CustomDetectionRuleRuleAssociationRequestDict](amazon_guardduty/models/custom_detection_rule_rule_association_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/update_custom_detection_rule_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/update_custom_detection_rule_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomDetectionRule

> Source: [CustomDetectionRule](amazon_guardduty/apis/custom_detection_rule.py)

<details>
<summary><code>def create_custom_detection_rule_association(*, body: CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCustomDetectionRuleAssociationResponse, CreateCustomDetectionRuleAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables a custom detection rule for your account by creating an association. You specify the rule and the mode in which it operates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.create_custom_detection_rule_association()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomDetectionRuleAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomDetectionRuleAssociationErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.create_custom_detection_rule_association()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomDetectionRuleAssociationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomDetectionRuleAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDetectionRuleAssociationRequest](amazon_guardduty/models/custom_detection_rule_association_request.py) \| [CustomDetectionRuleAssociationRequestDict](amazon_guardduty/models/custom_detection_rule_association_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateCustomDetectionRuleAssociationResponse](amazon_guardduty/models/create_custom_detection_rule_association_response.py), [CreateCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/create_custom_detection_rule_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCustomDetectionRuleAssociationResponse](amazon_guardduty/models/create_custom_detection_rule_association_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCustomDetectionRuleAssociationErrorBody](amazon_guardduty/errors/create_custom_detection_rule_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_detection_rule_org_configuration(*, body: CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateCustomDetectionRuleOrgConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an organization-level configuration that enables a custom detection rule across your organization. This operation is available only to the delegated administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.create_custom_detection_rule_org_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomDetectionRuleOrgConfigurationErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.create_custom_detection_rule_org_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomDetectionRuleOrgConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDetectionRuleOrgConfigurationRequest](amazon_guardduty/models/custom_detection_rule_org_configuration_request.py) \| [CustomDetectionRuleOrgConfigurationRequestDict](amazon_guardduty/models/custom_detection_rule_org_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/create_custom_detection_rule_org_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CreateCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/create_custom_detection_rule_org_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_detection_rule_org_configuration(rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCustomDetectionRuleOrgConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the organization-level configuration for a custom detection rule. This operation is available only to the delegated administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.delete_custom_detection_rule_org_configuration(
    "some example string", ModeVariantAqzxpl.LIVE
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomDetectionRuleOrgConfigurationErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.delete_custom_detection_rule_org_configuration(
    "some example string", ModeVariantAqzxpl.LIVE
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomDetectionRuleOrgConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>mode</code> | <code>[ModeVariantAqzxplOrStr](amazon_guardduty/models/enums/mode_variant_aqzxpl.py)</code> | The execution mode of the organization configuration to delete. Valid values: LIVE \| DRY_RUN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/delete_custom_detection_rule_org_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/delete_custom_detection_rule_org_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_detection_rule(rule_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCustomDetectionRuleResponse, GetCustomDetectionRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for a custom detection rule in GuardDuty, including its detection logic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.get_custom_detection_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDetectionRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDetectionRuleErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.get_custom_detection_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDetectionRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDetectionRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetCustomDetectionRuleResponse](amazon_guardduty/models/get_custom_detection_rule_response.py), [GetCustomDetectionRuleErrorBody](amazon_guardduty/errors/get_custom_detection_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCustomDetectionRuleResponse](amazon_guardduty/models/get_custom_detection_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCustomDetectionRuleErrorBody](amazon_guardduty/errors/get_custom_detection_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_detection_rule_org_configuration(rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCustomDetectionRuleOrgConfigurationResponse, GetCustomDetectionRuleOrgConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the organization-level configuration for a custom detection rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.get_custom_detection_rule_org_configuration(
    "some example string", ModeVariantAqzxpl.LIVE
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDetectionRuleOrgConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDetectionRuleOrgConfigurationErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.get_custom_detection_rule_org_configuration(
    "some example string", ModeVariantAqzxpl.LIVE
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCustomDetectionRuleOrgConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomDetectionRuleOrgConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>mode</code> | <code>[ModeVariantAqzxplOrStr](amazon_guardduty/models/enums/mode_variant_aqzxpl.py)</code> | The execution mode of the organization configuration to retrieve. Valid values: LIVE \| DRY_RUN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetCustomDetectionRuleOrgConfigurationResponse](amazon_guardduty/models/get_custom_detection_rule_org_configuration_response.py), [GetCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/get_custom_detection_rule_org_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCustomDetectionRuleOrgConfigurationResponse](amazon_guardduty/models/get_custom_detection_rule_org_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/get_custom_detection_rule_org_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_detection_rule_associations(*, max_results: int | None = None, next_token: str | None = None, rule_id: str | None = None, mode: ModeVariantAqzxplOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomDetectionRuleAssociationsResponse, ListCustomDetectionRuleAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all custom detection rule associations for your account. You can filter by rule ID and mode.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.list_custom_detection_rule_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDetectionRuleAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDetectionRuleAssociationsErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.list_custom_detection_rule_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDetectionRuleAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDetectionRuleAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single page. Minimum value of 1, maximum value of 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token from a previous response. Use this token to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>rule_id</code> | <code>str \| None</code> | The unique identifier for the custom detection rule to filter associations by.<br>**Default**: <code>None</code> |
| <code>mode</code> | <code>[ModeVariantAqzxplOrStr](amazon_guardduty/models/enums/mode_variant_aqzxpl.py) \| None</code> | The rule execution mode to filter associations by.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListCustomDetectionRuleAssociationsResponse](amazon_guardduty/models/list_custom_detection_rule_associations_response.py), [ListCustomDetectionRuleAssociationsErrorBody](amazon_guardduty/errors/list_custom_detection_rule_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomDetectionRuleAssociationsResponse](amazon_guardduty/models/list_custom_detection_rule_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomDetectionRuleAssociationsErrorBody](amazon_guardduty/errors/list_custom_detection_rule_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_detection_rule_org_configurations(*, max_results: int | None = None, next_token: str | None = None, status: StatusListCustomDetectionRuleOrgConfigurationsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomDetectionRuleOrgConfigurationsResponse, ListCustomDetectionRuleOrgConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all organization-level configurations for custom detection rules. You can filter the results by status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.list_custom_detection_rule_org_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDetectionRuleOrgConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDetectionRuleOrgConfigurationsErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.list_custom_detection_rule_org_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDetectionRuleOrgConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDetectionRuleOrgConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single page. Minimum value of 1, maximum value of 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token from a previous response. Use this token to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListCustomDetectionRuleOrgConfigurationsOrStr](amazon_guardduty/models/enums/status_list_custom_detection_rule_org_configurations.py) \| None</code> | The configuration status to filter by.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListCustomDetectionRuleOrgConfigurationsResponse](amazon_guardduty/models/list_custom_detection_rule_org_configurations_response.py), [ListCustomDetectionRuleOrgConfigurationsErrorBody](amazon_guardduty/errors/list_custom_detection_rule_org_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomDetectionRuleOrgConfigurationsResponse](amazon_guardduty/models/list_custom_detection_rule_org_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomDetectionRuleOrgConfigurationsErrorBody](amazon_guardduty/errors/list_custom_detection_rule_org_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_detection_rules(*, body: CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomDetectionRulesResponse, ListCustomDetectionRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all available custom detection rules in GuardDuty. You can filter the results by data source, severity, tactic, technique, and service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.list_custom_detection_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDetectionRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDetectionRulesErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.list_custom_detection_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomDetectionRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomDetectionRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomDetectionRuleRuleRequest](amazon_guardduty/models/custom_detection_rule_rule_request.py) \| [CustomDetectionRuleRuleRequestDict](amazon_guardduty/models/custom_detection_rule_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListCustomDetectionRulesResponse](amazon_guardduty/models/list_custom_detection_rules_response.py), [ListCustomDetectionRulesErrorBody](amazon_guardduty/errors/list_custom_detection_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomDetectionRulesResponse](amazon_guardduty/models/list_custom_detection_rules_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomDetectionRulesErrorBody](amazon_guardduty/errors/list_custom_detection_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_detection_rule_org_configuration(rule_id: str, *, body: CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateCustomDetectionRuleOrgConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the organization-level configuration for a custom detection rule, including the mode and include/exclude account lists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_detection_rule.with_raw_response.update_custom_detection_rule_org_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomDetectionRuleOrgConfigurationErrorBody
```

**Async**

```python
result = await async_client.custom_detection_rule.with_raw_response.update_custom_detection_rule_org_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomDetectionRuleOrgConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_id</code> | <code>str</code> | The unique identifier for the custom detection rule. |
| <code>body</code> | <code>[CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration](amazon_guardduty/models/custom_detection_rule_org_configuration_request_update_custom_detection_rule_org_configuration.py) \| [CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict](amazon_guardduty/models/custom_detection_rule_org_configuration_request_update_custom_detection_rule_org_configuration.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/update_custom_detection_rule_org_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCustomDetectionRuleOrgConfigurationErrorBody](amazon_guardduty/errors/update_custom_detection_rule_org_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Detector

> Source: [Detector](amazon_guardduty/apis/detector.py)

<details>
<summary><code>def accept_administrator_invitation2(detector_id: str, *, body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AcceptAdministratorInvitation2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that sent the invitation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.accept_administrator_invitation2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptAdministratorInvitation2ErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.accept_administrator_invitation2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptAdministratorInvitation2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>body</code> | <code>[DetectorAdministratorRequest](amazon_guardduty/models/detector_administrator_request.py) \| [DetectorAdministratorRequestDict](amazon_guardduty/models/detector_administrator_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [AcceptAdministratorInvitation2ErrorBody](amazon_guardduty/errors/accept_administrator_invitation2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AcceptAdministratorInvitation2ErrorBody](amazon_guardduty/errors/accept_administrator_invitation2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def accept_invitation(detector_id: str, *, body: DetectorMasterRequest | DetectorMasterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AcceptInvitationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts the invitation to be monitored by a GuardDuty administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.accept_invitation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitationErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.accept_invitation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMasterRequest](amazon_guardduty/models/detector_master_request.py) \| [DetectorMasterRequestDict](amazon_guardduty/models/detector_master_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [AcceptInvitationErrorBody](amazon_guardduty/errors/accept_invitation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInvitationErrorBody](amazon_guardduty/errors/accept_invitation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def archive_findings(detector_id: str, *, body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ArchiveFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can archive findings. Member accounts don't have permission to archive findings from their accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.archive_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ArchiveFindingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.archive_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ArchiveFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose findings you want to archive. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsArchiveRequest](amazon_guardduty/models/detector_findings_archive_request.py) \| [DetectorFindingsArchiveRequestDict](amazon_guardduty/models/detector_findings_archive_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [ArchiveFindingsErrorBody](amazon_guardduty/errors/archive_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ArchiveFindingsErrorBody](amazon_guardduty/errors/archive_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_detector(*, body: DetectorRequest | DetectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDetectorResponse, CreateDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a single GuardDuty detector. A detector is a resource that represents the GuardDuty service. To start using GuardDuty, you must create a detector in each Region where you enable the service. You can have only one detector per account per Region. All data sources are enabled in a new detector by default. When you don't specify any features, with an exception to RUNTIME_MONITORING, all the optional features are enabled by default. When you specify some of the features, any feature that is not specified in the API call gets enabled by default, with an exception to RUNTIME_MONITORING. Specifying both EKS Runtime Monitoring (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see Runtime Monitoring. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_detector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDetectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDetectorErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_detector()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDetectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DetectorRequest](amazon_guardduty/models/detector_request.py) \| [DetectorRequestDict](amazon_guardduty/models/detector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateDetectorResponse](amazon_guardduty/models/create_detector_response.py), [CreateDetectorErrorBody](amazon_guardduty/errors/create_detector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDetectorResponse](amazon_guardduty/models/create_detector_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDetectorErrorBody](amazon_guardduty/errors/create_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_filter(detector_id: str, *, body: DetectorFilterRequest | DetectorFilterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFilterResponse, CreateFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web Services account per Region is 100. For more information, see Quotas for GuardDuty.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFilterErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_filter("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID associated with the GuardDuty account for which you want to create a filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFilterRequest](amazon_guardduty/models/detector_filter_request.py) \| [DetectorFilterRequestDict](amazon_guardduty/models/detector_filter_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateFilterResponse](amazon_guardduty/models/create_filter_response.py), [CreateFilterErrorBody](amazon_guardduty/errors/create_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFilterResponse](amazon_guardduty/models/create_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFilterErrorBody](amazon_guardduty/errors/create_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_ip_set(detector_id: str, *, body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIpSetResponse, CreateIpSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications. GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the administrator account can use this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_ip_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIpSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_ip_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIpSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to create an IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorIpsetRequest](amazon_guardduty/models/detector_ipset_request.py) \| [DetectorIpsetRequestDict](amazon_guardduty/models/detector_ipset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateIpSetResponse](amazon_guardduty/models/create_ip_set_response.py), [CreateIpSetErrorBody](amazon_guardduty/errors/create_ip_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIpSetResponse](amazon_guardduty/models/create_ip_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIpSetErrorBody](amazon_guardduty/errors/create_ip_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_members(detector_id: str, *, body: DetectorMemberRequest | DetectorMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMembersResponse, CreateMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web Services account IDs. This step is a prerequisite for managing the associated member accounts either by invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty in the added member accounts, with the exception of the organization delegated administrator account. A delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member accounts in this request, irrespective of the accounts being new or existing members. For more information about the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to associate member accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberRequest](amazon_guardduty/models/detector_member_request.py) \| [DetectorMemberRequestDict](amazon_guardduty/models/detector_member_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateMembersResponse](amazon_guardduty/models/create_members_response.py), [CreateMembersErrorBody](amazon_guardduty/errors/create_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMembersResponse](amazon_guardduty/models/create_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMembersErrorBody](amazon_guardduty/errors/create_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_publishing_destination(detector_id: str, *, body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the findings, the destination resource must exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_publishing_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublishingDestinationErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_publishing_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublishingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the GuardDuty detector associated with the publishing destination. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorPublishingDestinationRequest](amazon_guardduty/models/detector_publishing_destination_request.py) \| [DetectorPublishingDestinationRequestDict](amazon_guardduty/models/detector_publishing_destination_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreatePublishingDestinationResponse](amazon_guardduty/models/create_publishing_destination_response.py), [CreatePublishingDestinationErrorBody](amazon_guardduty/errors/create_publishing_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePublishingDestinationResponse](amazon_guardduty/models/create_publishing_destination_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePublishingDestinationErrorBody](amazon_guardduty/errors/create_publishing_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sample_findings(detector_id: str, *, body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for findingTypes, the API generates sample findings of all supported finding types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_sample_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSampleFindingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_sample_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSampleFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector for which you need to create sample findings. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsCreateRequest](amazon_guardduty/models/detector_findings_create_request.py) \| [DetectorFindingsCreateRequestDict](amazon_guardduty/models/detector_findings_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateSampleFindingsErrorBody](amazon_guardduty/errors/create_sample_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CreateSampleFindingsErrorBody](amazon_guardduty/errors/create_sample_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_threat_intel_set(detector_id: str, *, body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.create_threat_intel_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThreatIntelSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.create_threat_intel_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThreatIntelSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to create a threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorThreatintelsetRequest](amazon_guardduty/models/detector_threatintelset_request.py) \| [DetectorThreatintelsetRequestDict](amazon_guardduty/models/detector_threatintelset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateThreatIntelSetResponse](amazon_guardduty/models/create_threat_intel_set_response.py), [CreateThreatIntelSetErrorBody](amazon_guardduty/errors/create_threat_intel_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateThreatIntelSetResponse](amazon_guardduty/models/create_threat_intel_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateThreatIntelSetErrorBody](amazon_guardduty/errors/create_threat_intel_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_detector(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon GuardDuty detector that is specified by the detector ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.delete_detector("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDetectorErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.delete_detector("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that you want to delete. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDetectorErrorBody](amazon_guardduty/errors/delete_detector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDetectorErrorBody](amazon_guardduty/errors/delete_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_filter(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the filter specified by the filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.delete_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFilterErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.delete_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>filter_name</code> | <code>str</code> | The name of the filter that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFilterErrorBody](amazon_guardduty/errors/delete_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFilterErrorBody](amazon_guardduty/errors/delete_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ip_set(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIpSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.delete_ip_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIpSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.delete_ip_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIpSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>ip_set_id</code> | <code>str</code> | The unique ID of the IPSet to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIpSetErrorBody](amazon_guardduty/errors/delete_ip_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIpSetErrorBody](amazon_guardduty/errors/delete_ip_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_members(detector_id: str, *, body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to disable GuardDuty for a member account in your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.delete_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.delete_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account whose members you want to delete. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberDeleteRequest](amazon_guardduty/models/detector_member_delete_request.py) \| [DetectorMemberDeleteRequestDict](amazon_guardduty/models/detector_member_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DeleteMembersResponse](amazon_guardduty/models/delete_members_response.py), [DeleteMembersErrorBody](amazon_guardduty/errors/delete_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteMembersResponse](amazon_guardduty/models/delete_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMembersErrorBody](amazon_guardduty/errors/delete_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_publishing_destination(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePublishingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the publishing definition with the specified destinationId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.delete_publishing_destination("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePublishingDestinationErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.delete_publishing_destination(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePublishingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the publishing destination to delete. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>destination_id</code> | <code>str</code> | The ID of the publishing destination to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePublishingDestinationErrorBody](amazon_guardduty/errors/delete_publishing_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePublishingDestinationErrorBody](amazon_guardduty/errors/delete_publishing_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_threat_intel_set(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteThreatIntelSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.delete_threat_intel_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThreatIntelSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.delete_threat_intel_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThreatIntelSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_intel_set_id</code> | <code>str</code> | The unique ID of the threatIntelSet that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteThreatIntelSetErrorBody](amazon_guardduty/errors/delete_threat_intel_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteThreatIntelSetErrorBody](amazon_guardduty/errors/delete_threat_intel_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_malware_scans(detector_id: str, *, body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMalwareScansResponse, DescribeMalwareScansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An administrator can view the malware scans for all the member accounts. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.describe_malware_scans("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMalwareScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMalwareScansErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.describe_malware_scans("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMalwareScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMalwareScansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that the request is associated with. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMalwareScansRequest](amazon_guardduty/models/detector_malware_scans_request.py) \| [DetectorMalwareScansRequestDict](amazon_guardduty/models/detector_malware_scans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DescribeMalwareScansResponse](amazon_guardduty/models/describe_malware_scans_response.py), [DescribeMalwareScansErrorBody](amazon_guardduty/errors/describe_malware_scans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMalwareScansResponse](amazon_guardduty/models/describe_malware_scans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMalwareScansErrorBody](amazon_guardduty/errors/describe_malware_scans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_organization_configuration2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfiguration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the account selected as the delegated administrator for GuardDuty. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.describe_organization_configuration2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfiguration2ErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.describe_organization_configuration2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfiguration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID of the delegated administrator for which you need to retrieve the information. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DescribeOrganizationConfigurationResponse](amazon_guardduty/models/describe_organization_configuration_response.py), [DescribeOrganizationConfiguration2ErrorBody](amazon_guardduty/errors/describe_organization_configuration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOrganizationConfigurationResponse](amazon_guardduty/models/describe_organization_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOrganizationConfiguration2ErrorBody](amazon_guardduty/errors/describe_organization_configuration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_publishing_destination(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the publishing destination specified by the provided destinationId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.describe_publishing_destination("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePublishingDestinationErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.describe_publishing_destination(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePublishingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the publishing destination to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>destination_id</code> | <code>str</code> | The ID of the publishing destination to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DescribePublishingDestinationResponse](amazon_guardduty/models/describe_publishing_destination_response.py), [DescribePublishingDestinationErrorBody](amazon_guardduty/errors/describe_publishing_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePublishingDestinationResponse](amazon_guardduty/models/describe_publishing_destination_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePublishingDestinationErrorBody](amazon_guardduty/errors/describe_publishing_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_from_administrator_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccount2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the current GuardDuty member account from its administrator account. When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to disable GuardDuty in a member account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.disassociate_from_administrator_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromAdministratorAccount2ErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.disassociate_from_administrator_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromAdministratorAccount2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateFromAdministratorAccount2ErrorBody](amazon_guardduty/errors/disassociate_from_administrator_account2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateFromAdministratorAccount2ErrorBody](amazon_guardduty/errors/disassociate_from_administrator_account2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_from_master_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the current GuardDuty member account from its administrator account. When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.disassociate_from_master_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromMasterAccountErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.disassociate_from_master_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromMasterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateFromMasterAccountErrorBody](amazon_guardduty/errors/disassociate_from_master_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateFromMasterAccountErrorBody](amazon_guardduty/errors/disassociate_from_master_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_members(detector_id: str, *, body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateMembersResponse, DisassociateMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates GuardDuty member accounts (from the current administrator account) specified by the account IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your organization. If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.disassociate_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.disassociate_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account whose members you want to disassociate from the administrator account. |
| <code>body</code> | <code>[DetectorMemberDisassociateRequest](amazon_guardduty/models/detector_member_disassociate_request.py) \| [DetectorMemberDisassociateRequestDict](amazon_guardduty/models/detector_member_disassociate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DisassociateMembersResponse](amazon_guardduty/models/disassociate_members_response.py), [DisassociateMembersErrorBody](amazon_guardduty/errors/disassociate_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateMembersResponse](amazon_guardduty/models/disassociate_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateMembersErrorBody](amazon_guardduty/errors/disassociate_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_administrator_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccount2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details of the GuardDuty administrator account associated with the current GuardDuty member account. Based on the type of account that runs this API, the following list shows how the API behavior varies: When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a member account runs this API, it will return the details of the GuardDuty administrator account that is associated with this calling member account. When an individual account (not associated with an organization) runs this API, it will return success (HTTP 200) but no content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_administrator_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdministratorAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdministratorAccount2ErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_administrator_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdministratorAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdministratorAccount2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetAdministratorAccountResponse](amazon_guardduty/models/get_administrator_account_response.py), [GetAdministratorAccount2ErrorBody](amazon_guardduty/errors/get_administrator_account2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAdministratorAccountResponse](amazon_guardduty/models/get_administrator_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAdministratorAccount2ErrorBody](amazon_guardduty/errors/get_administrator_account2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_coverage_statistics(detector_id: str, *, body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoverageStatisticsResponse, GetCoverageStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the statistics for all the resources associated with the active member accounts in your organization who have enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_coverage_statistics("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoverageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoverageStatisticsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_coverage_statistics("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoverageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoverageStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorCoverageStatisticsRequest](amazon_guardduty/models/detector_coverage_statistics_request.py) \| [DetectorCoverageStatisticsRequestDict](amazon_guardduty/models/detector_coverage_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetCoverageStatisticsResponse](amazon_guardduty/models/get_coverage_statistics_response.py), [GetCoverageStatisticsErrorBody](amazon_guardduty/errors/get_coverage_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoverageStatisticsResponse](amazon_guardduty/models/get_coverage_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoverageStatisticsErrorBody](amazon_guardduty/errors/get_coverage_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_detector(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDetectorResponse, GetDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a GuardDuty detector specified by the detectorId. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_detector("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDetectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetectorErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_detector("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDetectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that you want to get. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetDetectorResponse](amazon_guardduty/models/get_detector_response.py), [GetDetectorErrorBody](amazon_guardduty/errors/get_detector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDetectorResponse](amazon_guardduty/models/get_detector_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDetectorErrorBody](amazon_guardduty/errors/get_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_filter(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFilterResponse, GetFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of the filter specified by the filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFilterErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with this filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>filter_name</code> | <code>str</code> | The name of the filter you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetFilterResponse](amazon_guardduty/models/get_filter_response.py), [GetFilterErrorBody](amazon_guardduty/errors/get_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFilterResponse](amazon_guardduty/models/get_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFilterErrorBody](amazon_guardduty/errors/get_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings(detector_id: str, *, body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsResponse, GetFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes Amazon GuardDuty findings specified by finding IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose findings you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsGetRequest](amazon_guardduty/models/detector_findings_get_request.py) \| [DetectorFindingsGetRequestDict](amazon_guardduty/models/detector_findings_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetFindingsResponse](amazon_guardduty/models/get_findings_response.py), [GetFindingsErrorBody](amazon_guardduty/errors/get_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsResponse](amazon_guardduty/models/get_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsErrorBody](amazon_guardduty/errors/get_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings_statistics(detector_id: str, *, body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists GuardDuty findings statistics for the specified detector ID. You must provide either findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only when using groupBy. There might be regional differences because some flags might not be available in all the Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_findings_statistics("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsStatisticsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_findings_statistics("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector whose findings statistics you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsStatisticsRequest](amazon_guardduty/models/detector_findings_statistics_request.py) \| [DetectorFindingsStatisticsRequestDict](amazon_guardduty/models/detector_findings_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetFindingsStatisticsResponse](amazon_guardduty/models/get_findings_statistics_response.py), [GetFindingsStatisticsErrorBody](amazon_guardduty/errors/get_findings_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsStatisticsResponse](amazon_guardduty/models/get_findings_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsStatisticsErrorBody](amazon_guardduty/errors/get_findings_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ip_set(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIpSetResponse, GetIpSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the IPSet specified by the ipSetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_ip_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIpSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_ip_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIpSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>ip_set_id</code> | <code>str</code> | The unique ID of the IPSet to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetIpSetResponse](amazon_guardduty/models/get_ip_set_response.py), [GetIpSetErrorBody](amazon_guardduty/errors/get_ip_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIpSetResponse](amazon_guardduty/models/get_ip_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIpSetErrorBody](amazon_guardduty/errors/get_ip_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_malware_scan_settings(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of the malware scan settings. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_malware_scan_settings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareScanSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareScanSettingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_malware_scan_settings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareScanSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareScanSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with this scan. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMalwareScanSettingsResponse](amazon_guardduty/models/get_malware_scan_settings_response.py), [GetMalwareScanSettingsErrorBody](amazon_guardduty/errors/get_malware_scan_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMalwareScanSettingsResponse](amazon_guardduty/models/get_malware_scan_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMalwareScanSettingsErrorBody](amazon_guardduty/errors/get_malware_scan_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_master_account(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details for the GuardDuty administrator account associated with the current GuardDuty member account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_master_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMasterAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMasterAccountErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_master_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMasterAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMasterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMasterAccountResponse](amazon_guardduty/models/get_master_account_response.py), [GetMasterAccountErrorBody](amazon_guardduty/errors/get_master_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMasterAccountResponse](amazon_guardduty/models/get_master_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMasterAccountErrorBody](amazon_guardduty/errors/get_master_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_member_detectors(detector_id: str, *, body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMemberDetectorsResponse, GetMemberDetectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes which data sources are enabled for the member account's detector. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_member_detectors("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberDetectorsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_member_detectors("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberDetectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID for the administrator account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberDetectorGetRequest](amazon_guardduty/models/detector_member_detector_get_request.py) \| [DetectorMemberDetectorGetRequestDict](amazon_guardduty/models/detector_member_detector_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMemberDetectorsResponse](amazon_guardduty/models/get_member_detectors_response.py), [GetMemberDetectorsErrorBody](amazon_guardduty/errors/get_member_detectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMemberDetectorsResponse](amazon_guardduty/models/get_member_detectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMemberDetectorsErrorBody](amazon_guardduty/errors/get_member_detectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_members(detector_id: str, *, body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMembersResponse, GetMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberGetRequest](amazon_guardduty/models/detector_member_get_request.py) \| [DetectorMemberGetRequestDict](amazon_guardduty/models/detector_member_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMembersResponse](amazon_guardduty/models/get_members_response.py), [GetMembersErrorBody](amazon_guardduty/errors/get_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMembersResponse](amazon_guardduty/models/get_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMembersErrorBody](amazon_guardduty/errors/get_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_remaining_free_trial_days(detector_id: str, *, body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDaysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the number of days left for each data source used in the free trial period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_remaining_free_trial_days("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRemainingFreeTrialDaysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRemainingFreeTrialDaysErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_remaining_free_trial_days("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRemainingFreeTrialDaysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRemainingFreeTrialDaysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFreeTrialDaysRemainingRequest](amazon_guardduty/models/detector_free_trial_days_remaining_request.py) \| [DetectorFreeTrialDaysRemainingRequestDict](amazon_guardduty/models/detector_free_trial_days_remaining_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetRemainingFreeTrialDaysResponse](amazon_guardduty/models/get_remaining_free_trial_days_response.py), [GetRemainingFreeTrialDaysErrorBody](amazon_guardduty/errors/get_remaining_free_trial_days_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRemainingFreeTrialDaysResponse](amazon_guardduty/models/get_remaining_free_trial_days_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRemainingFreeTrialDaysErrorBody](amazon_guardduty/errors/get_remaining_free_trial_days_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_threat_intel_set(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetThreatIntelSetResponse, GetThreatIntelSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_threat_intel_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatIntelSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_threat_intel_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatIntelSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_intel_set_id</code> | <code>str</code> | The unique ID of the threatIntelSet that you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetThreatIntelSetResponse](amazon_guardduty/models/get_threat_intel_set_response.py), [GetThreatIntelSetErrorBody](amazon_guardduty/errors/get_threat_intel_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetThreatIntelSetResponse](amazon_guardduty/models/get_threat_intel_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetThreatIntelSetErrorBody](amazon_guardduty/errors/get_threat_intel_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_statistics(detector_id: str, *, body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost estimate. For more information, see Understanding How Usage Costs are Calculated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.get_usage_statistics("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageStatisticsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.get_usage_statistics("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose usage statistics you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorUsageStatisticsRequest](amazon_guardduty/models/detector_usage_statistics_request.py) \| [DetectorUsageStatisticsRequestDict](amazon_guardduty/models/detector_usage_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetUsageStatisticsResponse](amazon_guardduty/models/get_usage_statistics_response.py), [GetUsageStatisticsErrorBody](amazon_guardduty/errors/get_usage_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUsageStatisticsResponse](amazon_guardduty/models/get_usage_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsageStatisticsErrorBody](amazon_guardduty/errors/get_usage_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def invite_members(detector_id: str, *, body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InviteMembersResponse, InviteMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations. To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account can choose to accept the invitation from only one Amazon Web Services account. For more information, see Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a member account (by using DisassociateMembers) from your account, the details of the member account obtained by invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.invite_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InviteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InviteMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.invite_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InviteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InviteMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account with which you want to invite members. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberInviteRequest](amazon_guardduty/models/detector_member_invite_request.py) \| [DetectorMemberInviteRequestDict](amazon_guardduty/models/detector_member_invite_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[InviteMembersResponse](amazon_guardduty/models/invite_members_response.py), [InviteMembersErrorBody](amazon_guardduty/errors/invite_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InviteMembersResponse](amazon_guardduty/models/invite_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[InviteMembersErrorBody](amazon_guardduty/errors/invite_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_coverage(detector_id: str, *, body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoverageResponse, ListCoverageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all resources associated with the active member accounts in your organization. Make sure the accounts have Runtime Monitoring enabled and GuardDuty agent running on their resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_coverage("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverageErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_coverage("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector whose coverage details you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorCoverageRequest](amazon_guardduty/models/detector_coverage_request.py) \| [DetectorCoverageRequestDict](amazon_guardduty/models/detector_coverage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListCoverageResponse](amazon_guardduty/models/list_coverage_response.py), [ListCoverageErrorBody](amazon_guardduty/errors/list_coverage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoverageResponse](amazon_guardduty/models/list_coverage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoverageErrorBody](amazon_guardduty/errors/list_coverage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_detectors(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDetectorsResponse, ListDetectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists detectorIds of all the existing Amazon GuardDuty detector resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_detectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDetectorsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_detectors()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDetectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListDetectorsResponse](amazon_guardduty/models/list_detectors_response.py), [ListDetectorsErrorBody](amazon_guardduty/errors/list_detectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDetectorsResponse](amazon_guardduty/models/list_detectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDetectorsErrorBody](amazon_guardduty/errors/list_detectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_filters(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFiltersResponse, ListFiltersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the current filters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_filters("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFiltersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_filters("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFiltersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListFiltersResponse](amazon_guardduty/models/list_filters_response.py), [ListFiltersErrorBody](amazon_guardduty/errors/list_filters_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFiltersResponse](amazon_guardduty/models/list_filters_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFiltersErrorBody](amazon_guardduty/errors/list_filters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings(detector_id: str, *, body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists GuardDuty findings for the specified detector ID. There might be regional differences because some flags might not be available in all the Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose findings you want to list. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsRequest](amazon_guardduty/models/detector_findings_request.py) \| [DetectorFindingsRequestDict](amazon_guardduty/models/detector_findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListFindingsResponse](amazon_guardduty/models/list_findings_response.py), [ListFindingsErrorBody](amazon_guardduty/errors/list_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsResponse](amazon_guardduty/models/list_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsErrorBody](amazon_guardduty/errors/list_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ip_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIpSetsResponse, ListIpSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a member account, the IPSets returned are the IPSets from the associated administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_ip_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIpSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIpSetsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_ip_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIpSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIpSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListIpSetsResponse](amazon_guardduty/models/list_ip_sets_response.py), [ListIpSetsErrorBody](amazon_guardduty/errors/list_ip_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIpSetsResponse](amazon_guardduty/models/list_ip_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIpSetsErrorBody](amazon_guardduty/errors/list_ip_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, only_associated: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersResponse, ListMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists details about all member accounts for the current GuardDuty administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the member. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>only_associated</code> | <code>str \| None</code> | Specifies whether to only return associated members or to return all members (including members who haven't been invited yet or have been disassociated). Member accounts must have been previously associated with the GuardDuty administrator account using Create Members .<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListMembersResponse](amazon_guardduty/models/list_members_response.py), [ListMembersErrorBody](amazon_guardduty/errors/list_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersResponse](amazon_guardduty/models/list_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembersErrorBody](amazon_guardduty/errors/list_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_publishing_destinations(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of publishing destinations associated with the specified detectorId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_publishing_destinations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPublishingDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublishingDestinationsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_publishing_destinations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPublishingDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublishingDestinationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID for which you want to retrieve the publishing destination. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListPublishingDestinationsResponse](amazon_guardduty/models/list_publishing_destinations_response.py), [ListPublishingDestinationsErrorBody](amazon_guardduty/errors/list_publishing_destinations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPublishingDestinationsResponse](amazon_guardduty/models/list_publishing_destinations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPublishingDestinationsErrorBody](amazon_guardduty/errors/list_publishing_destinations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_threat_intel_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation from a member account, the ThreatIntelSets associated with the administrator account are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.list_threat_intel_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThreatIntelSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThreatIntelSetsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.list_threat_intel_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThreatIntelSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThreatIntelSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter to paginate results in the response. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListThreatIntelSetsResponse](amazon_guardduty/models/list_threat_intel_sets_response.py), [ListThreatIntelSetsErrorBody](amazon_guardduty/errors/list_threat_intel_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThreatIntelSetsResponse](amazon_guardduty/models/list_threat_intel_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThreatIntelSetsErrorBody](amazon_guardduty/errors/list_threat_intel_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_monitoring_members(detector_id: str, *, body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartMonitoringMembersResponse, StartMonitoringMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of accounts that you stopped monitoring with the StopMonitoringMembers operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.start_monitoring_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.start_monitoring_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty administrator account associated with the member accounts to monitor. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberStartRequest](amazon_guardduty/models/detector_member_start_request.py) \| [DetectorMemberStartRequestDict](amazon_guardduty/models/detector_member_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[StartMonitoringMembersResponse](amazon_guardduty/models/start_monitoring_members_response.py), [StartMonitoringMembersErrorBody](amazon_guardduty/errors/start_monitoring_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartMonitoringMembersResponse](amazon_guardduty/models/start_monitoring_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartMonitoringMembersErrorBody](amazon_guardduty/errors/start_monitoring_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_monitoring_members(detector_id: str, *, body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopMonitoringMembersResponse, StopMonitoringMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.stop_monitoring_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMonitoringMembersErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.stop_monitoring_members("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMonitoringMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the GuardDuty administrator account that is monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberStopRequest](amazon_guardduty/models/detector_member_stop_request.py) \| [DetectorMemberStopRequestDict](amazon_guardduty/models/detector_member_stop_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[StopMonitoringMembersResponse](amazon_guardduty/models/stop_monitoring_members_response.py), [StopMonitoringMembersErrorBody](amazon_guardduty/errors/stop_monitoring_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopMonitoringMembersResponse](amazon_guardduty/models/stop_monitoring_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopMonitoringMembersErrorBody](amazon_guardduty/errors/stop_monitoring_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unarchive_findings(detector_id: str, *, body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UnarchiveFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unarchives GuardDuty findings specified by the findingIds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.unarchive_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnarchiveFindingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.unarchive_findings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnarchiveFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector associated with the findings to unarchive. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsUnarchiveRequest](amazon_guardduty/models/detector_findings_unarchive_request.py) \| [DetectorFindingsUnarchiveRequestDict](amazon_guardduty/models/detector_findings_unarchive_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UnarchiveFindingsErrorBody](amazon_guardduty/errors/unarchive_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UnarchiveFindingsErrorBody](amazon_guardduty/errors/unarchive_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_detector(detector_id: str, *, body: DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the GuardDuty detector specified by the detector ID. Specifying both EKS Runtime Monitoring (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see Runtime Monitoring. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_detector("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_detector("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorRequestUpdateDetector](amazon_guardduty/models/detector_request_update_detector.py) \| [DetectorRequestUpdateDetectorDict](amazon_guardduty/models/detector_request_update_detector.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateDetectorErrorBody](amazon_guardduty/errors/update_detector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDetectorErrorBody](amazon_guardduty/errors/update_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_filter(detector_id: str, filter_name: str, *, body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the filter specified by the filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFilterErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that specifies the GuardDuty service where you want to update a filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>filter_name</code> | <code>str</code> | The name of the filter. |
| <code>body</code> | <code>[DetectorFilterRequestUpdateFilter](amazon_guardduty/models/detector_filter_request_update_filter.py) \| [DetectorFilterRequestUpdateFilterDict](amazon_guardduty/models/detector_filter_request_update_filter.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[UpdateFilterResponse](amazon_guardduty/models/update_filter_response.py), [UpdateFilterErrorBody](amazon_guardduty/errors/update_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateFilterResponse](amazon_guardduty/models/update_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFilterErrorBody](amazon_guardduty/errors/update_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_findings_feedback(detector_id: str, *, body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateFindingsFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Marks the specified GuardDuty findings as useful or not useful.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_findings_feedback("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsFeedbackErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_findings_feedback("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that is associated with the findings for which you want to update the feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsFeedbackRequest](amazon_guardduty/models/detector_findings_feedback_request.py) \| [DetectorFindingsFeedbackRequestDict](amazon_guardduty/models/detector_findings_feedback_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateFindingsFeedbackErrorBody](amazon_guardduty/errors/update_findings_feedback_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFindingsFeedbackErrorBody](amazon_guardduty/errors/update_findings_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ip_set(detector_id: str, ip_set_id: str, *, body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateIpSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the IPSet specified by the IPSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_ip_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIpSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_ip_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIpSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>ip_set_id</code> | <code>str</code> | The unique ID that specifies the IPSet that you want to update. |
| <code>body</code> | <code>[DetectorIpsetRequestUpdateIpSet](amazon_guardduty/models/detector_ipset_request_update_ip_set.py) \| [DetectorIpsetRequestUpdateIpSetDict](amazon_guardduty/models/detector_ipset_request_update_ip_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateIpSetErrorBody](amazon_guardduty/errors/update_ip_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIpSetErrorBody](amazon_guardduty/errors/update_ip_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_malware_scan_settings(detector_id: str, *, body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateMalwareScanSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the malware scan settings. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_malware_scan_settings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMalwareScanSettingsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_malware_scan_settings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMalwareScanSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that specifies the GuardDuty service where you want to update scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[GetMalwareScanSettingsResponse](amazon_guardduty/models/get_malware_scan_settings_response.py) \| [GetMalwareScanSettingsResponseDict](amazon_guardduty/models/get_malware_scan_settings_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateMalwareScanSettingsErrorBody](amazon_guardduty/errors/update_malware_scan_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMalwareScanSettingsErrorBody](amazon_guardduty/errors/update_malware_scan_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_member_detectors(detector_id: str, *, body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see Runtime Monitoring. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_member_detectors("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMemberDetectorsErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_member_detectors("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMemberDetectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID of the administrator account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberDetectorUpdateRequest](amazon_guardduty/models/detector_member_detector_update_request.py) \| [DetectorMemberDetectorUpdateRequestDict](amazon_guardduty/models/detector_member_detector_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[UpdateMemberDetectorsResponse](amazon_guardduty/models/update_member_detectors_response.py), [UpdateMemberDetectorsErrorBody](amazon_guardduty/errors/update_member_detectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateMemberDetectorsResponse](amazon_guardduty/models/update_member_detectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMemberDetectorsErrorBody](amazon_guardduty/errors/update_member_detectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_organization_configuration2(detector_id: str, *, body: DetectorAdminRequest | DetectorAdminRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateOrganizationConfiguration2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures the delegated administrator account with the provided values. You must provide a value for either autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see Runtime Monitoring. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_organization_configuration2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfiguration2ErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_organization_configuration2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfiguration2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that configures the delegated administrator. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorAdminRequest](amazon_guardduty/models/detector_admin_request.py) \| [DetectorAdminRequestDict](amazon_guardduty/models/detector_admin_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateOrganizationConfiguration2ErrorBody](amazon_guardduty/errors/update_organization_configuration2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateOrganizationConfiguration2ErrorBody](amazon_guardduty/errors/update_organization_configuration2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_publishing_destination(detector_id: str, destination_id: str, *, body: DetectorPublishingDestinationRequestUpdatePublishingDestination | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdatePublishingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about the publishing destination specified by the destinationId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_publishing_destination("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePublishingDestinationErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_publishing_destination(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePublishingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector associated with the publishing destinations to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>destination_id</code> | <code>str</code> | The ID of the publishing destination to update. |
| <code>body</code> | <code>[DetectorPublishingDestinationRequestUpdatePublishingDestination](amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py) \| [DetectorPublishingDestinationRequestUpdatePublishingDestinationDict](amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdatePublishingDestinationErrorBody](amazon_guardduty/errors/update_publishing_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePublishingDestinationErrorBody](amazon_guardduty/errors/update_publishing_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_threat_intel_set(detector_id: str, threat_intel_set_id: str, *, body: DetectorThreatintelsetRequestUpdateThreatIntelSet | DetectorThreatintelsetRequestUpdateThreatIntelSetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateThreatIntelSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector.with_raw_response.update_threat_intel_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatIntelSetErrorBody
```

**Async**

```python
result = await async_client.detector.with_raw_response.update_threat_intel_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatIntelSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_intel_set_id</code> | <code>str</code> | The unique ID that specifies the ThreatIntelSet that you want to update. |
| <code>body</code> | <code>[DetectorThreatintelsetRequestUpdateThreatIntelSet](amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py) \| [DetectorThreatintelsetRequestUpdateThreatIntelSetDict](amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateThreatIntelSetErrorBody](amazon_guardduty/errors/update_threat_intel_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThreatIntelSetErrorBody](amazon_guardduty/errors/update_threat_intel_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Filter

> Source: [Filter](amazon_guardduty/apis/filter.py)

<details>
<summary><code>def create_filter2(detector_id: str, *, body: DetectorFilterRequest | DetectorFilterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFilterResponse, CreateFilter2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web Services account per Region is 100. For more information, see Quotas for GuardDuty.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filter.with_raw_response.create_filter2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFilter2ErrorBody
```

**Async**

```python
result = await async_client.filter.with_raw_response.create_filter2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFilter2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID associated with the GuardDuty account for which you want to create a filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFilterRequest](amazon_guardduty/models/detector_filter_request.py) \| [DetectorFilterRequestDict](amazon_guardduty/models/detector_filter_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateFilterResponse](amazon_guardduty/models/create_filter_response.py), [CreateFilter2ErrorBody](amazon_guardduty/errors/create_filter2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFilterResponse](amazon_guardduty/models/create_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFilter2ErrorBody](amazon_guardduty/errors/create_filter2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_filter2(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFilter2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the filter specified by the filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filter.with_raw_response.delete_filter2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFilter2ErrorBody
```

**Async**

```python
result = await async_client.filter.with_raw_response.delete_filter2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFilter2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>filter_name</code> | <code>str</code> | The name of the filter that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFilter2ErrorBody](amazon_guardduty/errors/delete_filter2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFilter2ErrorBody](amazon_guardduty/errors/delete_filter2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_filter2(detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFilterResponse, GetFilter2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of the filter specified by the filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filter.with_raw_response.get_filter2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFilter2ErrorBody
```

**Async**

```python
result = await async_client.filter.with_raw_response.get_filter2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFilter2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with this filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>filter_name</code> | <code>str</code> | The name of the filter you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetFilterResponse](amazon_guardduty/models/get_filter_response.py), [GetFilter2ErrorBody](amazon_guardduty/errors/get_filter2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFilterResponse](amazon_guardduty/models/get_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFilter2ErrorBody](amazon_guardduty/errors/get_filter2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_filters2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFiltersResponse, ListFilters2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the current filters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filter.with_raw_response.list_filters2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFilters2ErrorBody
```

**Async**

```python
result = await async_client.filter.with_raw_response.list_filters2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFilters2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListFiltersResponse](amazon_guardduty/models/list_filters_response.py), [ListFilters2ErrorBody](amazon_guardduty/errors/list_filters2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFiltersResponse](amazon_guardduty/models/list_filters_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFilters2ErrorBody](amazon_guardduty/errors/list_filters2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_filter2(detector_id: str, filter_name: str, *, body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateFilterResponse, UpdateFilter2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the filter specified by the filter name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filter.with_raw_response.update_filter2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFilter2ErrorBody
```

**Async**

```python
result = await async_client.filter.with_raw_response.update_filter2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFilter2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that specifies the GuardDuty service where you want to update a filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>filter_name</code> | <code>str</code> | The name of the filter. |
| <code>body</code> | <code>[DetectorFilterRequestUpdateFilter](amazon_guardduty/models/detector_filter_request_update_filter.py) \| [DetectorFilterRequestUpdateFilterDict](amazon_guardduty/models/detector_filter_request_update_filter.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[UpdateFilterResponse](amazon_guardduty/models/update_filter_response.py), [UpdateFilter2ErrorBody](amazon_guardduty/errors/update_filter2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateFilterResponse](amazon_guardduty/models/update_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFilter2ErrorBody](amazon_guardduty/errors/update_filter2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Findings

> Source: [Findings](amazon_guardduty/apis/findings.py)

<details>
<summary><code>def archive_findings2(detector_id: str, *, body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ArchiveFindings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can archive findings. Member accounts don't have permission to archive findings from their accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.archive_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ArchiveFindings2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.archive_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ArchiveFindings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose findings you want to archive. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsArchiveRequest](amazon_guardduty/models/detector_findings_archive_request.py) \| [DetectorFindingsArchiveRequestDict](amazon_guardduty/models/detector_findings_archive_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [ArchiveFindings2ErrorBody](amazon_guardduty/errors/archive_findings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ArchiveFindings2ErrorBody](amazon_guardduty/errors/archive_findings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sample_findings2(detector_id: str, *, body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateSampleFindings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for findingTypes, the API generates sample findings of all supported finding types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.create_sample_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSampleFindings2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.create_sample_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSampleFindings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector for which you need to create sample findings. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsCreateRequest](amazon_guardduty/models/detector_findings_create_request.py) \| [DetectorFindingsCreateRequestDict](amazon_guardduty/models/detector_findings_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateSampleFindings2ErrorBody](amazon_guardduty/errors/create_sample_findings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CreateSampleFindings2ErrorBody](amazon_guardduty/errors/create_sample_findings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings2(detector_id: str, *, body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsResponse, GetFindings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes Amazon GuardDuty findings specified by finding IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindings2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose findings you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsGetRequest](amazon_guardduty/models/detector_findings_get_request.py) \| [DetectorFindingsGetRequestDict](amazon_guardduty/models/detector_findings_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetFindingsResponse](amazon_guardduty/models/get_findings_response.py), [GetFindings2ErrorBody](amazon_guardduty/errors/get_findings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsResponse](amazon_guardduty/models/get_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindings2ErrorBody](amazon_guardduty/errors/get_findings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings_statistics2(detector_id: str, *, body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatistics2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists GuardDuty findings statistics for the specified detector ID. You must provide either findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only when using groupBy. There might be regional differences because some flags might not be available in all the Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_findings_statistics2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsStatistics2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_findings_statistics2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsStatistics2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector whose findings statistics you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsStatisticsRequest](amazon_guardduty/models/detector_findings_statistics_request.py) \| [DetectorFindingsStatisticsRequestDict](amazon_guardduty/models/detector_findings_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetFindingsStatisticsResponse](amazon_guardduty/models/get_findings_statistics_response.py), [GetFindingsStatistics2ErrorBody](amazon_guardduty/errors/get_findings_statistics2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsStatisticsResponse](amazon_guardduty/models/get_findings_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsStatistics2ErrorBody](amazon_guardduty/errors/get_findings_statistics2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings2(detector_id: str, *, body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsResponse, ListFindings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists GuardDuty findings for the specified detector ID. There might be regional differences because some flags might not be available in all the Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.list_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindings2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.list_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose findings you want to list. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsRequest](amazon_guardduty/models/detector_findings_request.py) \| [DetectorFindingsRequestDict](amazon_guardduty/models/detector_findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListFindingsResponse](amazon_guardduty/models/list_findings_response.py), [ListFindings2ErrorBody](amazon_guardduty/errors/list_findings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsResponse](amazon_guardduty/models/list_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindings2ErrorBody](amazon_guardduty/errors/list_findings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unarchive_findings2(detector_id: str, *, body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UnarchiveFindings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unarchives GuardDuty findings specified by the findingIds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.unarchive_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnarchiveFindings2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.unarchive_findings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnarchiveFindings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector associated with the findings to unarchive. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsUnarchiveRequest](amazon_guardduty/models/detector_findings_unarchive_request.py) \| [DetectorFindingsUnarchiveRequestDict](amazon_guardduty/models/detector_findings_unarchive_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UnarchiveFindings2ErrorBody](amazon_guardduty/errors/unarchive_findings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UnarchiveFindings2ErrorBody](amazon_guardduty/errors/unarchive_findings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_findings_feedback2(detector_id: str, *, body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateFindingsFeedback2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Marks the specified GuardDuty findings as useful or not useful.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.update_findings_feedback2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsFeedback2ErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.update_findings_feedback2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFindingsFeedback2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that is associated with the findings for which you want to update the feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFindingsFeedbackRequest](amazon_guardduty/models/detector_findings_feedback_request.py) \| [DetectorFindingsFeedbackRequestDict](amazon_guardduty/models/detector_findings_feedback_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateFindingsFeedback2ErrorBody](amazon_guardduty/errors/update_findings_feedback2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFindingsFeedback2ErrorBody](amazon_guardduty/errors/update_findings_feedback2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InvestigationApi

> Source: [InvestigationApi](amazon_guardduty/apis/investigation_api.py)

<details>
<summary><code>def create_investigation(detector_id: str, *, body: DetectorInvestigationRequest | DetectorInvestigationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateInvestigationResponse, CreateInvestigationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API is currently available as a preview. During the preview, you can initiate up to 10 investigations per account per day, with a total limit of 100 investigations per account. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Initiates a GuardDuty investigation that automatically analyzes security findings, correlates related activity, performs account-level analysis, and produces a structured investigation summary with recommended next steps. Only the administrator account can create an investigation. Member accounts don't have permission to create investigations from their accounts. To use this operation, the AI_ANALYST feature must be enabled on your detector. This feature uses Amazon Bedrock models that leverage Cross-Region Inference (CRIS), which automatically selects the optimal Amazon Web Services Region within your geography to process the investigation analysis and generate the investigation report. This maximizes available compute resources, model availab

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.investigation_api.with_raw_response.create_investigation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInvestigationErrorBody
```

**Async**

```python
result = await async_client.investigation_api.with_raw_response.create_investigation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInvestigationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector for the account in which the investigation is created. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorInvestigationRequest](amazon_guardduty/models/detector_investigation_request.py) \| [DetectorInvestigationRequestDict](amazon_guardduty/models/detector_investigation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateInvestigationResponse](amazon_guardduty/models/create_investigation_response.py), [CreateInvestigationErrorBody](amazon_guardduty/errors/create_investigation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateInvestigationResponse](amazon_guardduty/models/create_investigation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateInvestigationErrorBody](amazon_guardduty/errors/create_investigation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_investigation(detector_id: str, investigation_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API is currently available as a preview. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Retrieves the results and status of a specific GuardDuty investigation. An administrator account can retrieve any investigation within the organization. Member accounts can only retrieve investigations that belong to them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.investigation_api.with_raw_response.get_investigation("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvestigationErrorBody
```

**Async**

```python
result = await async_client.investigation_api.with_raw_response.get_investigation(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvestigationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvestigationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector associated with the investigation. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>investigation_id</code> | <code>str</code> | The unique identifier of the investigation to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetInvestigationResponse](amazon_guardduty/models/get_investigation_response.py), [GetInvestigationErrorBody](amazon_guardduty/errors/get_investigation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInvestigationResponse](amazon_guardduty/models/get_investigation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInvestigationErrorBody](amazon_guardduty/errors/get_investigation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_investigations(detector_id: str, *, body: DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API is currently available as a preview. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Returns a list of investigations associated with the specified GuardDuty detector. An administrator account sees all investigations across the organization. Member accounts see only the investigations that belong to them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.investigation_api.with_raw_response.list_investigations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvestigationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvestigationsErrorBody
```

**Async**

```python
result = await async_client.investigation_api.with_raw_response.list_investigations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvestigationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvestigationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector whose investigations you want to list. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorInvestigationListRequest](amazon_guardduty/models/detector_investigation_list_request.py) \| [DetectorInvestigationListRequestDict](amazon_guardduty/models/detector_investigation_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListInvestigationsResponse](amazon_guardduty/models/list_investigations_response.py), [ListInvestigationsErrorBody](amazon_guardduty/errors/list_investigations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInvestigationsResponse](amazon_guardduty/models/list_investigations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInvestigationsErrorBody](amazon_guardduty/errors/list_investigations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InvitationApi

> Source: [InvitationApi](amazon_guardduty/apis/invitation_api.py)

<details>
<summary><code>def decline_invitations(*, body: InvitationDeclineRequest | InvitationDeclineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Declines invitations sent to the current member account by Amazon Web Services accounts specified by their account IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitation_api.with_raw_response.decline_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeclineInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeclineInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitation_api.with_raw_response.decline_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeclineInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeclineInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationDeclineRequest](amazon_guardduty/models/invitation_decline_request.py) \| [InvitationDeclineRequestDict](amazon_guardduty/models/invitation_decline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DeclineInvitationsResponse](amazon_guardduty/models/decline_invitations_response.py), [DeclineInvitationsErrorBody](amazon_guardduty/errors/decline_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeclineInvitationsResponse](amazon_guardduty/models/decline_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeclineInvitationsErrorBody](amazon_guardduty/errors/decline_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_invitations(*, body: InvitationDeleteRequest | InvitationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their account IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitation_api.with_raw_response.delete_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitation_api.with_raw_response.delete_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InvitationDeleteRequest](amazon_guardduty/models/invitation_delete_request.py) \| [InvitationDeleteRequestDict](amazon_guardduty/models/invitation_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DeleteInvitationsResponse](amazon_guardduty/models/delete_invitations_response.py), [DeleteInvitationsErrorBody](amazon_guardduty/errors/delete_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteInvitationsResponse](amazon_guardduty/models/delete_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteInvitationsErrorBody](amazon_guardduty/errors/delete_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_invitations_count(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the count of all GuardDuty membership invitations that were sent to the current member account except the currently accepted invitation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitation_api.with_raw_response.get_invitations_count()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvitationsCountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvitationsCountErrorBody
```

**Async**

```python
result = await async_client.invitation_api.with_raw_response.get_invitations_count()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInvitationsCountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvitationsCountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetInvitationsCountResponse](amazon_guardduty/models/get_invitations_count_response.py), [GetInvitationsCountErrorBody](amazon_guardduty/errors/get_invitations_count_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInvitationsCountResponse](amazon_guardduty/models/get_invitations_count_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInvitationsCountErrorBody](amazon_guardduty/errors/get_invitations_count_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_invitations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invitation_api.with_raw_response.list_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvitationsErrorBody
```

**Async**

```python
result = await async_client.invitation_api.with_raw_response.list_invitations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInvitationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvitationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListInvitationsResponse](amazon_guardduty/models/list_invitations_response.py), [ListInvitationsErrorBody](amazon_guardduty/errors/list_invitations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInvitationsResponse](amazon_guardduty/models/list_invitations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInvitationsErrorBody](amazon_guardduty/errors/list_invitations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ipset

> Source: [Ipset](amazon_guardduty/apis/ipset.py)

<details>
<summary><code>def create_ip_set2(detector_id: str, *, body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIpSetResponse, CreateIpSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications. GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the administrator account can use this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ipset.with_raw_response.create_ip_set2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIpSet2ErrorBody
```

**Async**

```python
result = await async_client.ipset.with_raw_response.create_ip_set2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIpSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to create an IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorIpsetRequest](amazon_guardduty/models/detector_ipset_request.py) \| [DetectorIpsetRequestDict](amazon_guardduty/models/detector_ipset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateIpSetResponse](amazon_guardduty/models/create_ip_set_response.py), [CreateIpSet2ErrorBody](amazon_guardduty/errors/create_ip_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIpSetResponse](amazon_guardduty/models/create_ip_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIpSet2ErrorBody](amazon_guardduty/errors/create_ip_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ip_set2(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIpSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ipset.with_raw_response.delete_ip_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIpSet2ErrorBody
```

**Async**

```python
result = await async_client.ipset.with_raw_response.delete_ip_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIpSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>ip_set_id</code> | <code>str</code> | The unique ID of the IPSet to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIpSet2ErrorBody](amazon_guardduty/errors/delete_ip_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIpSet2ErrorBody](amazon_guardduty/errors/delete_ip_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ip_set2(detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIpSetResponse, GetIpSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the IPSet specified by the ipSetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ipset.with_raw_response.get_ip_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIpSet2ErrorBody
```

**Async**

```python
result = await async_client.ipset.with_raw_response.get_ip_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIpSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIpSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>ip_set_id</code> | <code>str</code> | The unique ID of the IPSet to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetIpSetResponse](amazon_guardduty/models/get_ip_set_response.py), [GetIpSet2ErrorBody](amazon_guardduty/errors/get_ip_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIpSetResponse](amazon_guardduty/models/get_ip_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIpSet2ErrorBody](amazon_guardduty/errors/get_ip_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ip_sets2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIpSetsResponse, ListIpSets2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a member account, the IPSets returned are the IPSets from the associated administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ipset.with_raw_response.list_ip_sets2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIpSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIpSets2ErrorBody
```

**Async**

```python
result = await async_client.ipset.with_raw_response.list_ip_sets2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIpSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIpSets2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with IPSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListIpSetsResponse](amazon_guardduty/models/list_ip_sets_response.py), [ListIpSets2ErrorBody](amazon_guardduty/errors/list_ip_sets2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIpSetsResponse](amazon_guardduty/models/list_ip_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIpSets2ErrorBody](amazon_guardduty/errors/list_ip_sets2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ip_set2(detector_id: str, ip_set_id: str, *, body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateIpSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the IPSet specified by the IPSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ipset.with_raw_response.update_ip_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIpSet2ErrorBody
```

**Async**

```python
result = await async_client.ipset.with_raw_response.update_ip_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIpSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>ip_set_id</code> | <code>str</code> | The unique ID that specifies the IPSet that you want to update. |
| <code>body</code> | <code>[DetectorIpsetRequestUpdateIpSet](amazon_guardduty/models/detector_ipset_request_update_ip_set.py) \| [DetectorIpsetRequestUpdateIpSetDict](amazon_guardduty/models/detector_ipset_request_update_ip_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateIpSet2ErrorBody](amazon_guardduty/errors/update_ip_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIpSet2ErrorBody](amazon_guardduty/errors/update_ip_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MalwareProtectionPlan

> Source: [MalwareProtectionPlan](amazon_guardduty/apis/malware_protection_plan.py)

<details>
<summary><code>def create_malware_protection_plan(*, body: MalwareProtectionPlanRequest | MalwareProtectionPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMalwareProtectionPlanResponse, CreateMalwareProtectionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Malware Protection plan for the protected resource. When you create a Malware Protection plan, the Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web Services service terms for GuardDuty Malware Protection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_protection_plan.with_raw_response.create_malware_protection_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMalwareProtectionPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMalwareProtectionPlanErrorBody
```

**Async**

```python
result = await async_client.malware_protection_plan.with_raw_response.create_malware_protection_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMalwareProtectionPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMalwareProtectionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MalwareProtectionPlanRequest](amazon_guardduty/models/malware_protection_plan_request.py) \| [MalwareProtectionPlanRequestDict](amazon_guardduty/models/malware_protection_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateMalwareProtectionPlanResponse](amazon_guardduty/models/create_malware_protection_plan_response.py), [CreateMalwareProtectionPlanErrorBody](amazon_guardduty/errors/create_malware_protection_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMalwareProtectionPlanResponse](amazon_guardduty/models/create_malware_protection_plan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMalwareProtectionPlanErrorBody](amazon_guardduty/errors/create_malware_protection_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_malware_protection_plan(malware_protection_plan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteMalwareProtectionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the Malware Protection plan ID associated with the Malware Protection plan resource. Use this API only when you no longer want to protect the resource associated with this Malware Protection plan ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_protection_plan.with_raw_response.delete_malware_protection_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMalwareProtectionPlanErrorBody
```

**Async**

```python
result = await async_client.malware_protection_plan.with_raw_response.delete_malware_protection_plan(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMalwareProtectionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>malware_protection_plan_id</code> | <code>str</code> | A unique identifier associated with Malware Protection plan resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;str, [DeleteMalwareProtectionPlanErrorBody](amazon_guardduty/errors/delete_malware_protection_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMalwareProtectionPlanErrorBody](amazon_guardduty/errors/delete_malware_protection_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_malware_protection_plan(malware_protection_plan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMalwareProtectionPlanResponse, GetMalwareProtectionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the Malware Protection plan details associated with a Malware Protection plan ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_protection_plan.with_raw_response.get_malware_protection_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareProtectionPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareProtectionPlanErrorBody
```

**Async**

```python
result = await async_client.malware_protection_plan.with_raw_response.get_malware_protection_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareProtectionPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareProtectionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>malware_protection_plan_id</code> | <code>str</code> | A unique identifier associated with Malware Protection plan resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMalwareProtectionPlanResponse](amazon_guardduty/models/get_malware_protection_plan_response.py), [GetMalwareProtectionPlanErrorBody](amazon_guardduty/errors/get_malware_protection_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMalwareProtectionPlanResponse](amazon_guardduty/models/get_malware_protection_plan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMalwareProtectionPlanErrorBody](amazon_guardduty/errors/get_malware_protection_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_malware_protection_plans(*, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMalwareProtectionPlansResponse, ListMalwareProtectionPlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Malware Protection plan IDs associated with the protected resources in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_protection_plan.with_raw_response.list_malware_protection_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMalwareProtectionPlansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMalwareProtectionPlansErrorBody
```

**Async**

```python
result = await async_client.malware_protection_plan.with_raw_response.list_malware_protection_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMalwareProtectionPlansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMalwareProtectionPlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. The default page size is 100 plans.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListMalwareProtectionPlansResponse](amazon_guardduty/models/list_malware_protection_plans_response.py), [ListMalwareProtectionPlansErrorBody](amazon_guardduty/errors/list_malware_protection_plans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMalwareProtectionPlansResponse](amazon_guardduty/models/list_malware_protection_plans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMalwareProtectionPlansErrorBody](amazon_guardduty/errors/list_malware_protection_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_malware_protection_plan(malware_protection_plan_id: str, *, body: MalwareProtectionPlanRequestUpdateMalwareProtectionPlan | MalwareProtectionPlanRequestUpdateMalwareProtectionPlanDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateMalwareProtectionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Malware Protection plan resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_protection_plan.with_raw_response.update_malware_protection_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMalwareProtectionPlanErrorBody
```

**Async**

```python
result = await async_client.malware_protection_plan.with_raw_response.update_malware_protection_plan(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMalwareProtectionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>malware_protection_plan_id</code> | <code>str</code> | A unique identifier associated with the Malware Protection plan. |
| <code>body</code> | <code>[MalwareProtectionPlanRequestUpdateMalwareProtectionPlan](amazon_guardduty/models/malware_protection_plan_request_update_malware_protection_plan.py) \| [MalwareProtectionPlanRequestUpdateMalwareProtectionPlanDict](amazon_guardduty/models/malware_protection_plan_request_update_malware_protection_plan.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;str, [UpdateMalwareProtectionPlanErrorBody](amazon_guardduty/errors/update_malware_protection_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMalwareProtectionPlanErrorBody](amazon_guardduty/errors/update_malware_protection_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MalwareScanApi

> Source: [MalwareScanApi](amazon_guardduty/apis/malware_scan_api.py)

<details>
<summary><code>def describe_malware_scans2(detector_id: str, *, body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMalwareScansResponse, DescribeMalwareScans2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An administrator can view the malware scans for all the member accounts. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_scan_api.with_raw_response.describe_malware_scans2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMalwareScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMalwareScans2ErrorBody
```

**Async**

```python
result = await async_client.malware_scan_api.with_raw_response.describe_malware_scans2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMalwareScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMalwareScans2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that the request is associated with. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMalwareScansRequest](amazon_guardduty/models/detector_malware_scans_request.py) \| [DetectorMalwareScansRequestDict](amazon_guardduty/models/detector_malware_scans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DescribeMalwareScansResponse](amazon_guardduty/models/describe_malware_scans_response.py), [DescribeMalwareScans2ErrorBody](amazon_guardduty/errors/describe_malware_scans2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMalwareScansResponse](amazon_guardduty/models/describe_malware_scans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMalwareScans2ErrorBody](amazon_guardduty/errors/describe_malware_scans2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_malware_scan(scan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMalwareScanResponse, GetMalwareScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the detailed information for a specific malware scan. Each member account can view the malware scan details for their own account. An administrator can view malware scan details for all accounts in the organization. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_scan_api.with_raw_response.get_malware_scan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareScanErrorBody
```

**Async**

```python
result = await async_client.malware_scan_api.with_raw_response.get_malware_scan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scan_id</code> | <code>str</code> | A unique identifier that gets generated when you invoke the API without any error. Each malware scan has a corresponding scan ID. Using this scan ID, you can monitor the status of your malware scan. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMalwareScanResponse](amazon_guardduty/models/get_malware_scan_response.py), [GetMalwareScanErrorBody](amazon_guardduty/errors/get_malware_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMalwareScanResponse](amazon_guardduty/models/get_malware_scan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMalwareScanErrorBody](amazon_guardduty/errors/get_malware_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_guardduty/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_malware_scans(*, max_results: int | None = None, next_token: str | None = None, body: MalwareScanRequest | MalwareScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMalwareScansResponse, ListMalwareScansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An administrator can view the malware scans for all of its members' accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_scan_api.with_raw_response.list_malware_scans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMalwareScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMalwareScansErrorBody
```

**Async**

```python
result = await async_client.malware_scan_api.with_raw_response.list_malware_scans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMalwareScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMalwareScansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[MalwareScanRequest](amazon_guardduty/models/malware_scan_request.py) \| [MalwareScanRequestDict](amazon_guardduty/models/malware_scan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListMalwareScansResponse](amazon_guardduty/models/list_malware_scans_response.py), [ListMalwareScansErrorBody](amazon_guardduty/errors/list_malware_scans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMalwareScansResponse](amazon_guardduty/models/list_malware_scans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMalwareScansErrorBody](amazon_guardduty/errors/list_malware_scans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_malware_scan(*, body: MalwareScanStartRequest | MalwareScanStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartMalwareScanResponse, StartMalwareScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates the malware scan. Invoking this API will automatically create the Service-linked role in the corresponding account if the resourceArn belongs to an EC2 instance. When the malware scan starts, you can use the associated scan ID to track the status of the scan. For more information, see ListMalwareScans and GetMalwareScan. When you use this API, the Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web Services service terms for GuardDuty Malware Protection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.malware_scan_api.with_raw_response.start_malware_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMalwareScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMalwareScanErrorBody
```

**Async**

```python
result = await async_client.malware_scan_api.with_raw_response.start_malware_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMalwareScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMalwareScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MalwareScanStartRequest](amazon_guardduty/models/malware_scan_start_request.py) \| [MalwareScanStartRequestDict](amazon_guardduty/models/malware_scan_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[StartMalwareScanResponse](amazon_guardduty/models/start_malware_scan_response.py), [StartMalwareScanErrorBody](amazon_guardduty/errors/start_malware_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartMalwareScanResponse](amazon_guardduty/models/start_malware_scan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartMalwareScanErrorBody](amazon_guardduty/errors/start_malware_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_guardduty/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MasterApi

> Source: [MasterApi](amazon_guardduty/apis/master_api.py)

<details>
<summary><code>def accept_invitation2(detector_id: str, *, body: DetectorMasterRequest | DetectorMasterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AcceptInvitation2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts the invitation to be monitored by a GuardDuty administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.master_api.with_raw_response.accept_invitation2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitation2ErrorBody
```

**Async**

```python
result = await async_client.master_api.with_raw_response.accept_invitation2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptInvitation2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMasterRequest](amazon_guardduty/models/detector_master_request.py) \| [DetectorMasterRequestDict](amazon_guardduty/models/detector_master_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [AcceptInvitation2ErrorBody](amazon_guardduty/errors/accept_invitation2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AcceptInvitation2ErrorBody](amazon_guardduty/errors/accept_invitation2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_from_master_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateFromMasterAccount2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the current GuardDuty member account from its administrator account. When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.master_api.with_raw_response.disassociate_from_master_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromMasterAccount2ErrorBody
```

**Async**

```python
result = await async_client.master_api.with_raw_response.disassociate_from_master_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateFromMasterAccount2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateFromMasterAccount2ErrorBody](amazon_guardduty/errors/disassociate_from_master_account2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateFromMasterAccount2ErrorBody](amazon_guardduty/errors/disassociate_from_master_account2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_master_account2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMasterAccountResponse, GetMasterAccount2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details for the GuardDuty administrator account associated with the current GuardDuty member account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.master_api.with_raw_response.get_master_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMasterAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMasterAccount2ErrorBody
```

**Async**

```python
result = await async_client.master_api.with_raw_response.get_master_account2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMasterAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMasterAccount2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMasterAccountResponse](amazon_guardduty/models/get_master_account_response.py), [GetMasterAccount2ErrorBody](amazon_guardduty/errors/get_master_account2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMasterAccountResponse](amazon_guardduty/models/get_master_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMasterAccount2ErrorBody](amazon_guardduty/errors/get_master_account2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MemberApi

> Source: [MemberApi](amazon_guardduty/apis/member_api.py)

<details>
<summary><code>def create_members2(detector_id: str, *, body: DetectorMemberRequest | DetectorMemberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web Services account IDs. This step is a prerequisite for managing the associated member accounts either by invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty in the added member accounts, with the exception of the organization delegated administrator account. A delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member accounts in this request, irrespective of the accounts being new or existing members. For more information about the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.create_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.create_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to associate member accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberRequest](amazon_guardduty/models/detector_member_request.py) \| [DetectorMemberRequestDict](amazon_guardduty/models/detector_member_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateMembersResponse](amazon_guardduty/models/create_members_response.py), [CreateMembers2ErrorBody](amazon_guardduty/errors/create_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMembersResponse](amazon_guardduty/models/create_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMembers2ErrorBody](amazon_guardduty/errors/create_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_members2(detector_id: str, *, body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to disable GuardDuty for a member account in your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.delete_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.delete_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account whose members you want to delete. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberDeleteRequest](amazon_guardduty/models/detector_member_delete_request.py) \| [DetectorMemberDeleteRequestDict](amazon_guardduty/models/detector_member_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DeleteMembersResponse](amazon_guardduty/models/delete_members_response.py), [DeleteMembers2ErrorBody](amazon_guardduty/errors/delete_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteMembersResponse](amazon_guardduty/models/delete_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMembers2ErrorBody](amazon_guardduty/errors/delete_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_members2(detector_id: str, *, body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateMembersResponse, DisassociateMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates GuardDuty member accounts (from the current administrator account) specified by the account IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account details obtained from the CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your organization. If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the DeleteMembers

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.disassociate_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.disassociate_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account whose members you want to disassociate from the administrator account. |
| <code>body</code> | <code>[DetectorMemberDisassociateRequest](amazon_guardduty/models/detector_member_disassociate_request.py) \| [DetectorMemberDisassociateRequestDict](amazon_guardduty/models/detector_member_disassociate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DisassociateMembersResponse](amazon_guardduty/models/disassociate_members_response.py), [DisassociateMembers2ErrorBody](amazon_guardduty/errors/disassociate_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateMembersResponse](amazon_guardduty/models/disassociate_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateMembers2ErrorBody](amazon_guardduty/errors/disassociate_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_member_detectors2(detector_id: str, *, body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMemberDetectorsResponse, GetMemberDetectors2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes which data sources are enabled for the member account's detector. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.get_member_detectors2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberDetectors2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.get_member_detectors2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberDetectors2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID for the administrator account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberDetectorGetRequest](amazon_guardduty/models/detector_member_detector_get_request.py) \| [DetectorMemberDetectorGetRequestDict](amazon_guardduty/models/detector_member_detector_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMemberDetectorsResponse](amazon_guardduty/models/get_member_detectors_response.py), [GetMemberDetectors2ErrorBody](amazon_guardduty/errors/get_member_detectors2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMemberDetectorsResponse](amazon_guardduty/models/get_member_detectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMemberDetectors2ErrorBody](amazon_guardduty/errors/get_member_detectors2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_members2(detector_id: str, *, body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMembersResponse, GetMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.get_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.get_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberGetRequest](amazon_guardduty/models/detector_member_get_request.py) \| [DetectorMemberGetRequestDict](amazon_guardduty/models/detector_member_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMembersResponse](amazon_guardduty/models/get_members_response.py), [GetMembers2ErrorBody](amazon_guardduty/errors/get_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMembersResponse](amazon_guardduty/models/get_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMembers2ErrorBody](amazon_guardduty/errors/get_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def invite_members2(detector_id: str, *, body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InviteMembersResponse, InviteMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations. To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account can choose to accept the invitation from only one Amazon Web Services account. For more information, see Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a member account (by using DisassociateMembers) from your account, the details of the member account obtained by invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.invite_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InviteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InviteMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.invite_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InviteMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InviteMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account with which you want to invite members. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberInviteRequest](amazon_guardduty/models/detector_member_invite_request.py) \| [DetectorMemberInviteRequestDict](amazon_guardduty/models/detector_member_invite_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[InviteMembersResponse](amazon_guardduty/models/invite_members_response.py), [InviteMembers2ErrorBody](amazon_guardduty/errors/invite_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InviteMembersResponse](amazon_guardduty/models/invite_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[InviteMembers2ErrorBody](amazon_guardduty/errors/invite_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, only_associated: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersResponse, ListMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists details about all member accounts for the current GuardDuty administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.list_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.list_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the member. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>only_associated</code> | <code>str \| None</code> | Specifies whether to only return associated members or to return all members (including members who haven't been invited yet or have been disassociated). Member accounts must have been previously associated with the GuardDuty administrator account using Create Members .<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListMembersResponse](amazon_guardduty/models/list_members_response.py), [ListMembers2ErrorBody](amazon_guardduty/errors/list_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersResponse](amazon_guardduty/models/list_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembers2ErrorBody](amazon_guardduty/errors/list_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_monitoring_members2(detector_id: str, *, body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartMonitoringMembersResponse, StartMonitoringMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of accounts that you stopped monitoring with the StopMonitoringMembers operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.start_monitoring_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.start_monitoring_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMonitoringMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty administrator account associated with the member accounts to monitor. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberStartRequest](amazon_guardduty/models/detector_member_start_request.py) \| [DetectorMemberStartRequestDict](amazon_guardduty/models/detector_member_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[StartMonitoringMembersResponse](amazon_guardduty/models/start_monitoring_members_response.py), [StartMonitoringMembers2ErrorBody](amazon_guardduty/errors/start_monitoring_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartMonitoringMembersResponse](amazon_guardduty/models/start_monitoring_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartMonitoringMembers2ErrorBody](amazon_guardduty/errors/start_monitoring_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_monitoring_members2(detector_id: str, *, body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopMonitoringMembersResponse, StopMonitoringMembers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.stop_monitoring_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMonitoringMembers2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.stop_monitoring_members2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopMonitoringMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMonitoringMembers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the GuardDuty administrator account that is monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberStopRequest](amazon_guardduty/models/detector_member_stop_request.py) \| [DetectorMemberStopRequestDict](amazon_guardduty/models/detector_member_stop_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[StopMonitoringMembersResponse](amazon_guardduty/models/stop_monitoring_members_response.py), [StopMonitoringMembers2ErrorBody](amazon_guardduty/errors/stop_monitoring_members2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopMonitoringMembersResponse](amazon_guardduty/models/stop_monitoring_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopMonitoringMembers2ErrorBody](amazon_guardduty/errors/stop_monitoring_members2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_member_detectors2(detector_id: str, *, body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectors2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see Runtime Monitoring. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.member_api.with_raw_response.update_member_detectors2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMemberDetectors2ErrorBody
```

**Async**

```python
result = await async_client.member_api.with_raw_response.update_member_detectors2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMemberDetectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMemberDetectors2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID of the administrator account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorMemberDetectorUpdateRequest](amazon_guardduty/models/detector_member_detector_update_request.py) \| [DetectorMemberDetectorUpdateRequestDict](amazon_guardduty/models/detector_member_detector_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[UpdateMemberDetectorsResponse](amazon_guardduty/models/update_member_detectors_response.py), [UpdateMemberDetectors2ErrorBody](amazon_guardduty/errors/update_member_detectors2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateMemberDetectorsResponse](amazon_guardduty/models/update_member_detectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMemberDetectors2ErrorBody](amazon_guardduty/errors/update_member_detectors2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_guardduty/apis/operations.py)

<details>
<summary><code>def get_coverage_statistics2(detector_id: str, *, body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoverageStatisticsResponse, GetCoverageStatistics2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the statistics for all the resources associated with the active member accounts in your organization who have enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_coverage_statistics2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoverageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoverageStatistics2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_coverage_statistics2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoverageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoverageStatistics2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorCoverageStatisticsRequest](amazon_guardduty/models/detector_coverage_statistics_request.py) \| [DetectorCoverageStatisticsRequestDict](amazon_guardduty/models/detector_coverage_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetCoverageStatisticsResponse](amazon_guardduty/models/get_coverage_statistics_response.py), [GetCoverageStatistics2ErrorBody](amazon_guardduty/errors/get_coverage_statistics2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoverageStatisticsResponse](amazon_guardduty/models/get_coverage_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoverageStatistics2ErrorBody](amazon_guardduty/errors/get_coverage_statistics2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_malware_scan_settings2(detector_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of the malware scan settings. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_malware_scan_settings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareScanSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareScanSettings2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_malware_scan_settings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMalwareScanSettingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMalwareScanSettings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with this scan. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetMalwareScanSettingsResponse](amazon_guardduty/models/get_malware_scan_settings_response.py), [GetMalwareScanSettings2ErrorBody](amazon_guardduty/errors/get_malware_scan_settings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMalwareScanSettingsResponse](amazon_guardduty/models/get_malware_scan_settings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMalwareScanSettings2ErrorBody](amazon_guardduty/errors/get_malware_scan_settings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_organization_statistics(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetOrganizationStatisticsResponse, GetOrganizationStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves how many active member accounts have each feature enabled within GuardDuty. Only a delegated GuardDuty administrator of an organization can run this API. When you create a new organization, it might take up to 24 hours to generate the statistics for the entire organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_organization_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOrganizationStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationStatisticsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_organization_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOrganizationStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetOrganizationStatisticsResponse](amazon_guardduty/models/get_organization_statistics_response.py), [GetOrganizationStatisticsErrorBody](amazon_guardduty/errors/get_organization_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetOrganizationStatisticsResponse](amazon_guardduty/models/get_organization_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetOrganizationStatisticsErrorBody](amazon_guardduty/errors/get_organization_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_remaining_free_trial_days2(detector_id: str, *, body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDays2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the number of days left for each data source used in the free trial period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_remaining_free_trial_days2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRemainingFreeTrialDaysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRemainingFreeTrialDays2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_remaining_free_trial_days2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRemainingFreeTrialDaysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRemainingFreeTrialDays2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty member account. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorFreeTrialDaysRemainingRequest](amazon_guardduty/models/detector_free_trial_days_remaining_request.py) \| [DetectorFreeTrialDaysRemainingRequestDict](amazon_guardduty/models/detector_free_trial_days_remaining_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetRemainingFreeTrialDaysResponse](amazon_guardduty/models/get_remaining_free_trial_days_response.py), [GetRemainingFreeTrialDays2ErrorBody](amazon_guardduty/errors/get_remaining_free_trial_days2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRemainingFreeTrialDaysResponse](amazon_guardduty/models/get_remaining_free_trial_days_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRemainingFreeTrialDays2ErrorBody](amazon_guardduty/errors/get_remaining_free_trial_days2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_statistics2(detector_id: str, *, body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatistics2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost estimate. For more information, see Understanding How Usage Costs are Calculated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_usage_statistics2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageStatistics2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_usage_statistics2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUsageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageStatistics2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector that specifies the GuardDuty service whose usage statistics you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorUsageStatisticsRequest](amazon_guardduty/models/detector_usage_statistics_request.py) \| [DetectorUsageStatisticsRequestDict](amazon_guardduty/models/detector_usage_statistics_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetUsageStatisticsResponse](amazon_guardduty/models/get_usage_statistics_response.py), [GetUsageStatistics2ErrorBody](amazon_guardduty/errors/get_usage_statistics2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUsageStatisticsResponse](amazon_guardduty/models/get_usage_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsageStatistics2ErrorBody](amazon_guardduty/errors/get_usage_statistics2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_coverage2(detector_id: str, *, body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoverageResponse, ListCoverage2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all resources associated with the active member accounts in your organization. Make sure the accounts have Runtime Monitoring enabled and GuardDuty agent running on their resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_coverage2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverage2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_coverage2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverage2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector whose coverage details you want to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorCoverageRequest](amazon_guardduty/models/detector_coverage_request.py) \| [DetectorCoverageRequestDict](amazon_guardduty/models/detector_coverage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListCoverageResponse](amazon_guardduty/models/list_coverage_response.py), [ListCoverage2ErrorBody](amazon_guardduty/errors/list_coverage2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoverageResponse](amazon_guardduty/models/list_coverage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoverage2ErrorBody](amazon_guardduty/errors/list_coverage2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_object_malware_scan(*, body: ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SendObjectMalwareScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a malware scan for a specific S3 object. This API allows you to perform on-demand malware scanning of individual objects in S3 buckets that have Malware Protection for S3 enabled. When you use this API, the Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web Services service terms for GuardDuty Malware Protection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_object_malware_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendObjectMalwareScanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_object_malware_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendObjectMalwareScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ObjectMalwareScanSendRequest](amazon_guardduty/models/object_malware_scan_send_request.py) \| [ObjectMalwareScanSendRequestDict](amazon_guardduty/models/object_malware_scan_send_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [SendObjectMalwareScanErrorBody](amazon_guardduty/errors/send_object_malware_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[SendObjectMalwareScanErrorBody](amazon_guardduty/errors/send_object_malware_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_malware_scan_settings2(detector_id: str, *, body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateMalwareScanSettings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the malware scan settings. There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see Regions and endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_malware_scan_settings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMalwareScanSettings2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_malware_scan_settings2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMalwareScanSettings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that specifies the GuardDuty service where you want to update scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[GetMalwareScanSettingsResponse](amazon_guardduty/models/get_malware_scan_settings_response.py) \| [GetMalwareScanSettingsResponseDict](amazon_guardduty/models/get_malware_scan_settings_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateMalwareScanSettings2ErrorBody](amazon_guardduty/errors/update_malware_scan_settings2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMalwareScanSettings2ErrorBody](amazon_guardduty/errors/update_malware_scan_settings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Publishingdestination

> Source: [Publishingdestination](amazon_guardduty/apis/publishingdestination.py)

<details>
<summary><code>def create_publishing_destination2(detector_id: str, *, body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestination2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the findings, the destination resource must exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.publishingdestination.with_raw_response.create_publishing_destination2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublishingDestination2ErrorBody
```

**Async**

```python
result = await async_client.publishingdestination.with_raw_response.create_publishing_destination2(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublishingDestination2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the GuardDuty detector associated with the publishing destination. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorPublishingDestinationRequest](amazon_guardduty/models/detector_publishing_destination_request.py) \| [DetectorPublishingDestinationRequestDict](amazon_guardduty/models/detector_publishing_destination_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreatePublishingDestinationResponse](amazon_guardduty/models/create_publishing_destination_response.py), [CreatePublishingDestination2ErrorBody](amazon_guardduty/errors/create_publishing_destination2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePublishingDestinationResponse](amazon_guardduty/models/create_publishing_destination_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePublishingDestination2ErrorBody](amazon_guardduty/errors/create_publishing_destination2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_publishing_destination2(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePublishingDestination2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the publishing definition with the specified destinationId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.publishingdestination.with_raw_response.delete_publishing_destination2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePublishingDestination2ErrorBody
```

**Async**

```python
result = await async_client.publishingdestination.with_raw_response.delete_publishing_destination2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePublishingDestination2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the publishing destination to delete. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>destination_id</code> | <code>str</code> | The ID of the publishing destination to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePublishingDestination2ErrorBody](amazon_guardduty/errors/delete_publishing_destination2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePublishingDestination2ErrorBody](amazon_guardduty/errors/delete_publishing_destination2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_publishing_destination2(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestination2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the publishing destination specified by the provided destinationId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.publishingdestination.with_raw_response.describe_publishing_destination2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePublishingDestination2ErrorBody
```

**Async**

```python
result = await async_client.publishingdestination.with_raw_response.describe_publishing_destination2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePublishingDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePublishingDestination2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the publishing destination to retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>destination_id</code> | <code>str</code> | The ID of the publishing destination to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[DescribePublishingDestinationResponse](amazon_guardduty/models/describe_publishing_destination_response.py), [DescribePublishingDestination2ErrorBody](amazon_guardduty/errors/describe_publishing_destination2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePublishingDestinationResponse](amazon_guardduty/models/describe_publishing_destination_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePublishingDestination2ErrorBody](amazon_guardduty/errors/describe_publishing_destination2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_publishing_destinations2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinations2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of publishing destinations associated with the specified detectorId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.publishingdestination.with_raw_response.list_publishing_destinations2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPublishingDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublishingDestinations2ErrorBody
```

**Async**

```python
result = await async_client.publishingdestination.with_raw_response.list_publishing_destinations2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPublishingDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublishingDestinations2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detector ID for which you want to retrieve the publishing destination. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListPublishingDestinationsResponse](amazon_guardduty/models/list_publishing_destinations_response.py), [ListPublishingDestinations2ErrorBody](amazon_guardduty/errors/list_publishing_destinations2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPublishingDestinationsResponse](amazon_guardduty/models/list_publishing_destinations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPublishingDestinations2ErrorBody](amazon_guardduty/errors/list_publishing_destinations2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_publishing_destination2(detector_id: str, destination_id: str, *, body: DetectorPublishingDestinationRequestUpdatePublishingDestination | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdatePublishingDestination2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about the publishing destination specified by the destinationId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.publishingdestination.with_raw_response.update_publishing_destination2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePublishingDestination2ErrorBody
```

**Async**

```python
result = await async_client.publishingdestination.with_raw_response.update_publishing_destination2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePublishingDestination2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The ID of the detector associated with the publishing destinations to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>destination_id</code> | <code>str</code> | The ID of the publishing destination to update. |
| <code>body</code> | <code>[DetectorPublishingDestinationRequestUpdatePublishingDestination](amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py) \| [DetectorPublishingDestinationRequestUpdatePublishingDestinationDict](amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdatePublishingDestination2ErrorBody](amazon_guardduty/errors/update_publishing_destination2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePublishingDestination2ErrorBody](amazon_guardduty/errors/update_publishing_destination2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_guardduty/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tags for a resource. Tagging is currently supported for detectors, finding filters, IP sets, threat intel sets, and publishing destination, with a limit of 50 tags per resource. When invoked, this operation returns all assigned tags for a given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) for the given GuardDuty resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListTagsForResourceResponse](amazon_guardduty/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_guardduty/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_guardduty/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_guardduty/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) for the GuardDuty resource to apply a tag to. |
| <code>body</code> | <code>[TagsRequest](amazon_guardduty/models/tags_request.py) \| [TagsRequestDict](amazon_guardduty/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_guardduty/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_guardduty/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) for the resource to remove tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_guardduty/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_guardduty/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Threatentityset

> Source: [Threatentityset](amazon_guardduty/apis/threatentityset.py)

<details>
<summary><code>def create_threat_entity_set(detector_id: str, *, body: DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateThreatEntitySetResponse, CreateThreatEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new threat entity set. In a threat entity set, you can provide known malicious threat entities for your Amazon Web Services environment. GuardDuty generates findings based on the entries in the threat entity sets. Only users of the administrator account can manage entity sets, which automatically apply to member accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatentityset.with_raw_response.create_threat_entity_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThreatEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThreatEntitySetErrorBody
```

**Async**

```python
result = await async_client.threatentityset.with_raw_response.create_threat_entity_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThreatEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThreatEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to create a threat entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorThreatentitysetRequest](amazon_guardduty/models/detector_threatentityset_request.py) \| [DetectorThreatentitysetRequestDict](amazon_guardduty/models/detector_threatentityset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateThreatEntitySetResponse](amazon_guardduty/models/create_threat_entity_set_response.py), [CreateThreatEntitySetErrorBody](amazon_guardduty/errors/create_threat_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateThreatEntitySetResponse](amazon_guardduty/models/create_threat_entity_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateThreatEntitySetErrorBody](amazon_guardduty/errors/create_threat_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_threat_entity_set(detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteThreatEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the threat entity set that is associated with the specified threatEntitySetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatentityset.with_raw_response.delete_threat_entity_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThreatEntitySetErrorBody
```

**Async**

```python
result = await async_client.threatentityset.with_raw_response.delete_threat_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThreatEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the threat entity set resource. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_entity_set_id</code> | <code>str</code> | The unique ID that helps GuardDuty identify which threat entity set needs to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteThreatEntitySetErrorBody](amazon_guardduty/errors/delete_threat_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteThreatEntitySetErrorBody](amazon_guardduty/errors/delete_threat_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_threat_entity_set(detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetThreatEntitySetResponse, GetThreatEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the threat entity set associated with the specified threatEntitySetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatentityset.with_raw_response.get_threat_entity_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThreatEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatEntitySetErrorBody
```

**Async**

```python
result = await async_client.threatentityset.with_raw_response.get_threat_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThreatEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the threat entity set resource. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_entity_set_id</code> | <code>str</code> | The unique ID that helps GuardDuty identify the threat entity set. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetThreatEntitySetResponse](amazon_guardduty/models/get_threat_entity_set_response.py), [GetThreatEntitySetErrorBody](amazon_guardduty/errors/get_threat_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetThreatEntitySetResponse](amazon_guardduty/models/get_threat_entity_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetThreatEntitySetErrorBody](amazon_guardduty/errors/get_threat_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_threat_entity_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThreatEntitySetsResponse, ListThreatEntitySetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the threat entity sets associated with the specified GuardDuty detector ID. If you use this operation from a member account, the threat entity sets that are returned as a response, belong to the administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatentityset.with_raw_response.list_threat_entity_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThreatEntitySetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThreatEntitySetsErrorBody
```

**Async**

```python
result = await async_client.threatentityset.with_raw_response.list_threat_entity_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThreatEntitySetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThreatEntitySetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector that is associated with this threat entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListThreatEntitySetsResponse](amazon_guardduty/models/list_threat_entity_sets_response.py), [ListThreatEntitySetsErrorBody](amazon_guardduty/errors/list_threat_entity_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThreatEntitySetsResponse](amazon_guardduty/models/list_threat_entity_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThreatEntitySetsErrorBody](amazon_guardduty/errors/list_threat_entity_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_threat_entity_set(detector_id: str, threat_entity_set_id: str, *, body: DetectorThreatentitysetRequestUpdateThreatEntitySet | DetectorThreatentitysetRequestUpdateThreatEntitySetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateThreatEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the threat entity set associated with the specified threatEntitySetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatentityset.with_raw_response.update_threat_entity_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatEntitySetErrorBody
```

**Async**

```python
result = await async_client.threatentityset.with_raw_response.update_threat_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector associated with the threat entity set that you want to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_entity_set_id</code> | <code>str</code> | The ID returned by GuardDuty after updating the threat entity set resource. |
| <code>body</code> | <code>[DetectorThreatentitysetRequestUpdateThreatEntitySet](amazon_guardduty/models/detector_threatentityset_request_update_threat_entity_set.py) \| [DetectorThreatentitysetRequestUpdateThreatEntitySetDict](amazon_guardduty/models/detector_threatentityset_request_update_threat_entity_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateThreatEntitySetErrorBody](amazon_guardduty/errors/update_threat_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThreatEntitySetErrorBody](amazon_guardduty/errors/update_threat_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Threatintelset

> Source: [Threatintelset](amazon_guardduty/apis/threatintelset.py)

<details>
<summary><code>def create_threat_intel_set2(detector_id: str, *, body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatintelset.with_raw_response.create_threat_intel_set2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThreatIntelSet2ErrorBody
```

**Async**

```python
result = await async_client.threatintelset.with_raw_response.create_threat_intel_set2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThreatIntelSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to create a threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorThreatintelsetRequest](amazon_guardduty/models/detector_threatintelset_request.py) \| [DetectorThreatintelsetRequestDict](amazon_guardduty/models/detector_threatintelset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateThreatIntelSetResponse](amazon_guardduty/models/create_threat_intel_set_response.py), [CreateThreatIntelSet2ErrorBody](amazon_guardduty/errors/create_threat_intel_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateThreatIntelSetResponse](amazon_guardduty/models/create_threat_intel_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateThreatIntelSet2ErrorBody](amazon_guardduty/errors/create_threat_intel_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_threat_intel_set2(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteThreatIntelSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatintelset.with_raw_response.delete_threat_intel_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThreatIntelSet2ErrorBody
```

**Async**

```python
result = await async_client.threatintelset.with_raw_response.delete_threat_intel_set2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThreatIntelSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_intel_set_id</code> | <code>str</code> | The unique ID of the threatIntelSet that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteThreatIntelSet2ErrorBody](amazon_guardduty/errors/delete_threat_intel_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteThreatIntelSet2ErrorBody](amazon_guardduty/errors/delete_threat_intel_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_threat_intel_set2(detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetThreatIntelSetResponse, GetThreatIntelSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatintelset.with_raw_response.get_threat_intel_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatIntelSet2ErrorBody
```

**Async**

```python
result = await async_client.threatintelset.with_raw_response.get_threat_intel_set2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThreatIntelSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThreatIntelSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_intel_set_id</code> | <code>str</code> | The unique ID of the threatIntelSet that you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetThreatIntelSetResponse](amazon_guardduty/models/get_threat_intel_set_response.py), [GetThreatIntelSet2ErrorBody](amazon_guardduty/errors/get_threat_intel_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetThreatIntelSetResponse](amazon_guardduty/models/get_threat_intel_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetThreatIntelSet2ErrorBody](amazon_guardduty/errors/get_threat_intel_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_threat_intel_sets2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSets2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation from a member account, the ThreatIntelSets associated with the administrator account are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatintelset.with_raw_response.list_threat_intel_sets2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThreatIntelSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThreatIntelSets2ErrorBody
```

**Async**

```python
result = await async_client.threatintelset.with_raw_response.list_threat_intel_sets2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThreatIntelSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThreatIntelSets2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector that is associated with the threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter to paginate results in the response. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListThreatIntelSetsResponse](amazon_guardduty/models/list_threat_intel_sets_response.py), [ListThreatIntelSets2ErrorBody](amazon_guardduty/errors/list_threat_intel_sets2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThreatIntelSetsResponse](amazon_guardduty/models/list_threat_intel_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThreatIntelSets2ErrorBody](amazon_guardduty/errors/list_threat_intel_sets2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_threat_intel_set2(detector_id: str, threat_intel_set_id: str, *, body: DetectorThreatintelsetRequestUpdateThreatIntelSet | DetectorThreatintelsetRequestUpdateThreatIntelSetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateThreatIntelSet2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.threatintelset.with_raw_response.update_threat_intel_set2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatIntelSet2ErrorBody
```

**Async**

```python
result = await async_client.threatintelset.with_raw_response.update_threat_intel_set2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThreatIntelSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>threat_intel_set_id</code> | <code>str</code> | The unique ID that specifies the ThreatIntelSet that you want to update. |
| <code>body</code> | <code>[DetectorThreatintelsetRequestUpdateThreatIntelSet](amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py) \| [DetectorThreatintelsetRequestUpdateThreatIntelSetDict](amazon_guardduty/models/detector_threatintelset_request_update_threat_intel_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateThreatIntelSet2ErrorBody](amazon_guardduty/errors/update_threat_intel_set2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThreatIntelSet2ErrorBody](amazon_guardduty/errors/update_threat_intel_set2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_guardduty/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Trustedentityset

> Source: [Trustedentityset](amazon_guardduty/apis/trustedentityset.py)

<details>
<summary><code>def create_trusted_entity_set(detector_id: str, *, body: DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTrustedEntitySetResponse, CreateTrustedEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new trusted entity set. In the trusted entity set, you can provide IP addresses and domains that you believe are secure for communication in your Amazon Web Services environment. GuardDuty will not generate findings for the entries that are specified in a trusted entity set. At any given time, you can have only one trusted entity set. Only users of the administrator account can manage the entity sets, which automatically apply to member accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustedentityset.with_raw_response.create_trusted_entity_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTrustedEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustedEntitySetErrorBody
```

**Async**

```python
result = await async_client.trustedentityset.with_raw_response.create_trusted_entity_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTrustedEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustedEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector of the GuardDuty account for which you want to create a trusted entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>body</code> | <code>[DetectorTrustedentitysetRequest](amazon_guardduty/models/detector_trustedentityset_request.py) \| [DetectorTrustedentitysetRequestDict](amazon_guardduty/models/detector_trustedentityset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[CreateTrustedEntitySetResponse](amazon_guardduty/models/create_trusted_entity_set_response.py), [CreateTrustedEntitySetErrorBody](amazon_guardduty/errors/create_trusted_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTrustedEntitySetResponse](amazon_guardduty/models/create_trusted_entity_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTrustedEntitySetErrorBody](amazon_guardduty/errors/create_trusted_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_trusted_entity_set(detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteTrustedEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the trusted entity set that is associated with the specified trustedEntitySetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustedentityset.with_raw_response.delete_trusted_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustedEntitySetErrorBody
```

**Async**

```python
result = await async_client.trustedentityset.with_raw_response.delete_trusted_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustedEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the detector associated with the trusted entity set resource. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>trusted_entity_set_id</code> | <code>str</code> | The unique ID that helps GuardDuty identify which trusted entity set needs to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteTrustedEntitySetErrorBody](amazon_guardduty/errors/delete_trusted_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTrustedEntitySetErrorBody](amazon_guardduty/errors/delete_trusted_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trusted_entity_set(detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTrustedEntitySetResponse, GetTrustedEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the trusted entity set associated with the specified trustedEntitySetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustedentityset.with_raw_response.get_trusted_entity_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTrustedEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustedEntitySetErrorBody
```

**Async**

```python
result = await async_client.trustedentityset.with_raw_response.get_trusted_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTrustedEntitySetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustedEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector associated with this trusted entity set. |
| <code>trusted_entity_set_id</code> | <code>str</code> | The unique ID that helps GuardDuty identify the trusted entity set. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[GetTrustedEntitySetResponse](amazon_guardduty/models/get_trusted_entity_set_response.py), [GetTrustedEntitySetErrorBody](amazon_guardduty/errors/get_trusted_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTrustedEntitySetResponse](amazon_guardduty/models/get_trusted_entity_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTrustedEntitySetErrorBody](amazon_guardduty/errors/get_trusted_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trusted_entity_sets(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTrustedEntitySetsResponse, ListTrustedEntitySetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the trusted entity sets associated with the specified GuardDuty detector ID. If you use this operation from a member account, the trusted entity sets that are returned as a response, belong to the administrator account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustedentityset.with_raw_response.list_trusted_entity_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrustedEntitySetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrustedEntitySetsErrorBody
```

**Async**

```python
result = await async_client.trustedentityset.with_raw_response.list_trusted_entity_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrustedEntitySetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrustedEntitySetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector that is associated with this threat entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>max_results</code> | <code>int \| None</code> | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;[ListTrustedEntitySetsResponse](amazon_guardduty/models/list_trusted_entity_sets_response.py), [ListTrustedEntitySetsErrorBody](amazon_guardduty/errors/list_trusted_entity_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTrustedEntitySetsResponse](amazon_guardduty/models/list_trusted_entity_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTrustedEntitySetsErrorBody](amazon_guardduty/errors/list_trusted_entity_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_trusted_entity_set(detector_id: str, trusted_entity_set_id: str, *, body: DetectorTrustedentitysetRequestUpdateTrustedEntitySet | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateTrustedEntitySetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the trusted entity set associated with the specified trustedEntitySetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trustedentityset.with_raw_response.update_trusted_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrustedEntitySetErrorBody
```

**Async**

```python
result = await async_client.trustedentityset.with_raw_response.update_trusted_entity_set(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrustedEntitySetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>detector_id</code> | <code>str</code> | The unique ID of the GuardDuty detector associated with the threat entity set that you want to update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API. |
| <code>trusted_entity_set_id</code> | <code>str</code> | The ID returned by GuardDuty after updating the trusted entity set resource. |
| <code>body</code> | <code>[DetectorTrustedentitysetRequestUpdateTrustedEntitySet](amazon_guardduty/models/detector_trustedentityset_request_update_trusted_entity_set.py) \| [DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict](amazon_guardduty/models/detector_trustedentityset_request_update_trusted_entity_set.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_guardduty/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_guardduty/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateTrustedEntitySetErrorBody](amazon_guardduty/errors/update_trusted_entity_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateTrustedEntitySetErrorBody](amazon_guardduty/errors/update_trusted_entity_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_guardduty/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_guardduty/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_guardduty/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

