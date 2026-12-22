# CustomConnector

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**customconnectorsCreateCustomConnectors**](#customconnectorscreatecustomconnectors) | **POST** /custom-connectors/ | Add one or more custom MCPs|
|[**customconnectorsDeleteCustomConnector**](#customconnectorsdeletecustomconnector) | **DELETE** /custom-connectors/{public_id} | Delete a custom MCP|
|[**customconnectorsDetectCustomConnector**](#customconnectorsdetectcustomconnector) | **POST** /custom-connectors/detect | Detect how an MCP server wants to be signed in to|
|[**customconnectorsListCustomConnectors**](#customconnectorslistcustomconnectors) | **GET** /custom-connectors/ | List the custom MCPs I can use or manage|
|[**customconnectorsUpdateCustomConnector**](#customconnectorsupdatecustomconnector) | **PATCH** /custom-connectors/{public_id} | Edit a custom MCP: its name, description, connection, switch, approval or trust, or tell it who signs in|

# **customconnectorsCreateCustomConnectors**
> Array<CustomConnectorOut> customconnectorsCreateCustomConnectors(requestParameters: CustomConnectorCustomconnectorsCreateCustomConnectorsRequest)

Add MCP servers from a URL or a pasted JSON config.  A JSON config can declare several servers; all of them are added, so pasting a real config does not silently drop the entries after the first. The whole request is rejected if any entry is invalid. An OAuth server is checked for sign-in metadata and its client is set up here, once for all its users.

### Example

```typescript
import {
    CustomConnector,
    Configuration,
    CustomConnectorCreate
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CustomConnector(configuration);

let customConnectorCreate: CustomConnectorCreate; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.customconnectorsCreateCustomConnectors({
    customConnectorCreate,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CustomConnectorCustomconnectorsCreateCustomConnectorsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **customConnectorCreate** | **CustomConnectorCreate**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<CustomConnectorOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**422** | Malformed config, a stdio server, a non-http(s) URL, a URL that does not resolve to a public address, an OAuth setup the server rejects, or too many MCPs. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **customconnectorsDeleteCustomConnector**
> customconnectorsDeleteCustomConnector(requestParameters: CustomConnectorCustomconnectorsDeleteCustomConnectorRequest)

Deletes every user\'s sign-in with it (cascade).

### Example

```typescript
import {
    CustomConnector,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CustomConnector(configuration);

let publicId: string; //Public id of the MCP. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.customconnectorsDeleteCustomConnector({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CustomConnectorCustomconnectorsDeleteCustomConnectorRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] | Public id of the MCP. | defaults to undefined|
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

# **customconnectorsDetectCustomConnector**
> DetectOut customconnectorsDetectCustomConnector(requestParameters: CustomConnectorCustomconnectorsDetectCustomConnectorRequest)

Connect once without signing in. A server that lists its tools needs no sign-in; one that answers 401 is checked for OAuth metadata.

### Example

```typescript
import {
    CustomConnector,
    Configuration,
    DetectIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CustomConnector(configuration);

let detectIn: DetectIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.customconnectorsDetectCustomConnector({
    detectIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CustomConnectorCustomconnectorsDetectCustomConnectorRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **detectIn** | **DetectIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DetectOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **customconnectorsListCustomConnectors**
> Array<CustomConnectorOut> customconnectorsListCustomConnectors(requestParameters: CustomConnectorCustomconnectorsListCustomConnectorsRequest = {})


### Example

```typescript
import {
    CustomConnector,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CustomConnector(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.customconnectorsListCustomConnectors({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CustomConnectorCustomconnectorsListCustomConnectorsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<CustomConnectorOut>**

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

# **customconnectorsUpdateCustomConnector**
> CustomConnectorOut customconnectorsUpdateCustomConnector(requestParameters: CustomConnectorCustomconnectorsUpdateCustomConnectorRequest)

`enabled` on an organisation MCP is the caller\'s own switch, so anyone who may use it may flip it. Everything else needs `_may_manage`; `trusted` needs `TRUST_CUSTOM_MCP` on top. A changed URL, headers or sign-in is checked against the server as when it was added, and signs everyone out.

### Example

```typescript
import {
    CustomConnector,
    Configuration,
    CustomConnectorUpdate
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CustomConnector(configuration);

let publicId: string; //Public id of the MCP. (default to undefined)
let customConnectorUpdate: CustomConnectorUpdate; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.customconnectorsUpdateCustomConnector({
    publicId,
    customConnectorUpdate,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CustomConnectorCustomconnectorsUpdateCustomConnectorRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **customConnectorUpdate** | **CustomConnectorUpdate**|  | |
| **publicId** | [**string**] | Public id of the MCP. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**CustomConnectorOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

