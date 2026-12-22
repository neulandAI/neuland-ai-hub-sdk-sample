# Query

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**queryQuery**](#queryquery) | **GET** /query/{path} | Proxy a PostgREST query|
|[**queryQueryRpc**](#queryqueryrpc) | **GET** /query/rpc/{path} | Proxy a PostgREST RPC call|

# **queryQuery**
> any queryQuery(requestParameters: QueryQueryQueryRequest)

Forward the request to the upstream PostgREST service and return its response.

### Example

```typescript
import {
    Query,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Query(configuration);

let path: string; //PostgREST resource path to proxy. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.queryQuery({
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`QueryQueryQueryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **path** | [**string**] | PostgREST resource path to proxy. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**502** | The upstream PostgREST service is unavailable. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **queryQueryRpc**
> any queryQueryRpc(requestParameters: QueryQueryQueryRpcRequest)

Forward the request to an upstream PostgREST RPC endpoint and return its response.

### Example

```typescript
import {
    Query,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Query(configuration);

let path: string; //PostgREST RPC function name to invoke. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.queryQueryRpc({
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`QueryQueryQueryRpcRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **path** | [**string**] | PostgREST RPC function name to invoke. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**502** | The upstream PostgREST service is unavailable. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

