# TenantPluginApprovals

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**tenantsDeletePluginApproval**](#tenantsdeletepluginapproval) | **DELETE** /tenants/{tenant_id}/plugins/{tool_id}/approval | Remove a tenant\&#39;s approval for a plugin (nnext\&#39;s own rule applies)|
|[**tenantsListPluginApprovals**](#tenantslistpluginapprovals) | **GET** /tenants/{tenant_id}/plugins/approvals | List a tenant\&#39;s plugin approvals|
|[**tenantsSetPluginApproval**](#tenantssetpluginapproval) | **PUT** /tenants/{tenant_id}/plugins/{tool_id}/approval | Set a tenant\&#39;s approval for a plugin|

# **tenantsDeletePluginApproval**
> tenantsDeletePluginApproval(requestParameters: TenantPluginApprovalsTenantsDeletePluginApprovalRequest)


### Example

```typescript
import {
    TenantPluginApprovals,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new TenantPluginApprovals(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let toolId: string; //Public id of the plugin\'s tool row. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeletePluginApproval({
    tenantId,
    toolId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantPluginApprovalsTenantsDeletePluginApprovalRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **toolId** | [**string**] | Public id of the plugin\&#39;s tool row. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsListPluginApprovals**
> Array<PluginApprovalOut> tenantsListPluginApprovals(requestParameters: TenantPluginApprovalsTenantsListPluginApprovalsRequest)


### Example

```typescript
import {
    TenantPluginApprovals,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new TenantPluginApprovals(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsListPluginApprovals({
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantPluginApprovalsTenantsListPluginApprovalsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<PluginApprovalOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsSetPluginApproval**
> tenantsSetPluginApproval(requestParameters: TenantPluginApprovalsTenantsSetPluginApprovalRequest)


### Example

```typescript
import {
    TenantPluginApprovals,
    Configuration,
    PluginApprovalIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new TenantPluginApprovals(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let toolId: string; //Public id of the plugin\'s tool row. (default to undefined)
let pluginApprovalIn: PluginApprovalIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsSetPluginApproval({
    tenantId,
    toolId,
    pluginApprovalIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantPluginApprovalsTenantsSetPluginApprovalRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **pluginApprovalIn** | **PluginApprovalIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **toolId** | [**string**] | Public id of the plugin\&#39;s tool row. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

