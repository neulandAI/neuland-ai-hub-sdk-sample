# ApiKey

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**apiCreateKey**](#apicreatekey) | **POST** /api/key/ | Create an API key|
|[**apiRevokeApiKey**](#apirevokeapikey) | **PATCH** /api/key/revoke/{api_key_id} | Revoke an API key|

# **apiCreateKey**
> ApiKeyCreateResponse apiCreateKey(requestParameters: ApiKeyApiCreateKeyRequest = {})

Create an API key for the current user; the secret is returned only once.

### Example

```typescript
import {
    ApiKey,
    Configuration,
    ApiKeyCreateRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ApiKey(configuration);

let cookieName: string; // (optional) (default to undefined)
let apiKeyCreateRequest: ApiKeyCreateRequest; // (optional)

const { status, data } = await apiInstance.apiCreateKey({
    cookieName,
    apiKeyCreateRequest
});
```

### Parameters

Pass these as properties of one request object (`ApiKeyApiCreateKeyRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **apiKeyCreateRequest** | **ApiKeyCreateRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ApiKeyCreateResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **apiRevokeApiKey**
> apiRevokeApiKey(requestParameters: ApiKeyApiRevokeApiKeyRequest)

Deactivate an API key so it can no longer authenticate requests.  Revoking your own key needs no permission: withdrawing a credential is never an escalation, and gating it would strand keys whose holder just lost the permission that minted them. Revoking someone else\'s key needs MANAGE_API_KEYS in that key\'s tenant (an Operator, any key) — the path an admin uses to clean up keys left by members. A caller allowed neither gets the same 404 as an unknown id, so the endpoint cannot confirm which key ids exist. Only a browser session may revoke, never an API key.

### Example

```typescript
import {
    ApiKey,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ApiKey(configuration);

let apiKeyId: string; //Public id of the API key to revoke. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.apiRevokeApiKey({
    apiKeyId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ApiKeyApiRevokeApiKeyRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **apiKeyId** | [**string**] | Public id of the API key to revoke. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**404** | No API key exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

