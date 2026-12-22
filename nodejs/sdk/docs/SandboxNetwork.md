# SandboxNetwork

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**sandboxnetworkReadSandboxNetworkRules**](#sandboxnetworkreadsandboxnetworkrules) | **GET** /sandbox-network/rules | The sandbox network rules of the tenant\&#39;s groups and people|
|[**sandboxnetworkSetSandboxNetworkRule**](#sandboxnetworksetsandboxnetworkrule) | **PUT** /sandbox-network/rules | Set the sandbox network rule of a group or a person|

# **sandboxnetworkReadSandboxNetworkRules**
> Array<SandboxNetworkRuleRow> sandboxnetworkReadSandboxNetworkRules(requestParameters: SandboxNetworkSandboxnetworkReadSandboxNetworkRulesRequest = {})


### Example

```typescript
import {
    SandboxNetwork,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SandboxNetwork(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sandboxnetworkReadSandboxNetworkRules({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SandboxNetworkSandboxnetworkReadSandboxNetworkRulesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<SandboxNetworkRuleRow>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**403** | Tenant admin privileges required. |  -  |
|**404** | No such group or person in the caller\&#39;s tenant. |  -  |
|**409** | This deployment\&#39;s nnext does not read the Hub\&#39;s switches. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **sandboxnetworkSetSandboxNetworkRule**
> SandboxNetworkRuleOut sandboxnetworkSetSandboxNetworkRule(requestParameters: SandboxNetworkSandboxnetworkSetSandboxNetworkRuleRequest)


### Example

```typescript
import {
    SandboxNetwork,
    Configuration,
    SandboxNetworkRuleIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SandboxNetwork(configuration);

let sandboxNetworkRuleIn: SandboxNetworkRuleIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sandboxnetworkSetSandboxNetworkRule({
    sandboxNetworkRuleIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SandboxNetworkSandboxnetworkSetSandboxNetworkRuleRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sandboxNetworkRuleIn** | **SandboxNetworkRuleIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SandboxNetworkRuleOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**403** | Tenant admin privileges required. |  -  |
|**404** | No such group or person in the caller\&#39;s tenant. |  -  |
|**409** | This deployment\&#39;s nnext does not read the Hub\&#39;s switches. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

