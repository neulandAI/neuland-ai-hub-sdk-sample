# AgentAuthProtocol

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1Answer**](#v1answer) | **POST** /v1/agent-approvals/{user_code} | Answer an approval request|
|[**v1Creations**](#v1creations) | **GET** /v1/agent-creations | What agents have created|
|[**v1Detail**](#v1detail) | **GET** /v1/agent-approvals/{user_code} | What one approval request is asking for|
|[**v1Enable**](#v1enable) | **POST** /v1/agent-hosts/enable | Turn on agent hosting for yourself|
|[**v1Link**](#v1link) | **POST** /v1/agent-hosts/{public_id}/link | Link a host to yourself|
|[**v1ListHosts**](#v1listhosts) | **GET** /v1/agent-hosts | Hosts registered in this tenant|
|[**v1Mine**](#v1mine) | **GET** /v1/agents | Agents acting for you|
|[**v1RegisterHost**](#v1registerhost) | **POST** /v1/agent-hosts | Register a host\&#39;s public key|
|[**v1RevokeHostById**](#v1revokehostbyid) | **POST** /v1/agent-hosts/{public_id}/revoke | Revoke a host and every agent under it|
|[**v1RevokeMine**](#v1revokemine) | **POST** /v1/agents/{agent_id}/revoke | Stop one of your agents|
|[**v1TenantAgents**](#v1tenantagents) | **GET** /v1/agent-directory | The agents of the caller\&#39;s tenant|
|[**v1Unlink**](#v1unlink) | **POST** /v1/agent-hosts/{public_id}/unlink | Unlink a host from yourself|
|[**v1Waiting**](#v1waiting) | **GET** /v1/agent-approvals | Approval requests waiting on the caller|

# **v1Answer**
> { [key: string]: any; } v1Answer(requestParameters: AgentAuthProtocolV1AnswerRequest)

Approve some, all or none of an approval request as the session\'s user.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let userCode: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let requestBody: { [key: string]: any; }; // (optional)

const { status, data } = await apiInstance.v1Answer({
    userCode,
    cookieName,
    requestBody
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1AnswerRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **requestBody** | **{ [key: string]: any; }**|  | |
| **userCode** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1Creations**
> Array<{ [key: string]: any; }> v1Creations(requestParameters: AgentAuthProtocolV1CreationsRequest = {})

List a page of what agents created for the caller, or the tenant with MANAGE_AGENTS, newest first.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let agentId: string; // (optional) (default to undefined)
let limit: number; // (optional) (default to 200)
let offset: number; // (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Creations({
    agentId,
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1CreationsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **agentId** | [**string**] |  | (optional) defaults to undefined|
| **limit** | [**number**] |  | (optional) defaults to 200|
| **offset** | [**number**] |  | (optional) defaults to 0|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<{ [key: string]: any; }>**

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

# **v1Detail**
> { [key: string]: any; } v1Detail(requestParameters: AgentAuthProtocolV1DetailRequest)


### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let userCode: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Detail({
    userCode,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1DetailRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userCode** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1Enable**
> { [key: string]: any; } v1Enable(requestParameters: AgentAuthProtocolV1EnableRequest)

Register a runtime\'s host key and link it to the caller in one call. Idempotent per caller, name and key; a key once unlinked or revoked is refused.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let requestBody: { [key: string]: any; }; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Enable({
    requestBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1EnableRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **requestBody** | **{ [key: string]: any; }**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1Link**
> { [key: string]: any; } v1Link(requestParameters: AgentAuthProtocolV1LinkRequest)

Link a host to the caller so its agents act with the caller\'s authority.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Link({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1LinkRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1ListHosts**
> Array<{ [key: string]: any; }> v1ListHosts(requestParameters: AgentAuthProtocolV1ListHostsRequest = {})

The tenant\'s hosts for whoever manages agents; anyone else\'s own hosts only.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListHosts({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1ListHostsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<{ [key: string]: any; }>**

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

# **v1Mine**
> Array<{ [key: string]: any; }> v1Mine(requestParameters: AgentAuthProtocolV1MineRequest = {})


### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Mine({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1MineRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<{ [key: string]: any; }>**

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

# **v1RegisterHost**
> { [key: string]: any; } v1RegisterHost(requestParameters: AgentAuthProtocolV1RegisterHostRequest)


### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let requestBody: { [key: string]: any; }; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RegisterHost({
    requestBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1RegisterHostRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **requestBody** | **{ [key: string]: any; }**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1RevokeHostById**
> { [key: string]: any; } v1RevokeHostById(requestParameters: AgentAuthProtocolV1RevokeHostByIdRequest)


### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RevokeHostById({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1RevokeHostByIdRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1RevokeMine**
> { [key: string]: any; } v1RevokeMine(requestParameters: AgentAuthProtocolV1RevokeMineRequest)

Permanently revoke one of the caller\'s own agents and its object access.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let agentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RevokeMine({
    agentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1RevokeMineRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **agentId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1TenantAgents**
> Array<DirAgent> v1TenantAgents(requestParameters: AgentAuthProtocolV1TenantAgentsRequest = {})

One page of the caller\'s tenant\'s agents, newest first, with who answers for it.

### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let limit: number; // (optional) (default to 200)
let offset: number; // (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1TenantAgents({
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1TenantAgentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **limit** | [**number**] |  | (optional) defaults to 200|
| **offset** | [**number**] |  | (optional) defaults to 0|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<DirAgent>**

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

# **v1Unlink**
> { [key: string]: any; } v1Unlink(requestParameters: AgentAuthProtocolV1UnlinkRequest)


### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Unlink({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1UnlinkRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1Waiting**
> Array<{ [key: string]: any; }> v1Waiting(requestParameters: AgentAuthProtocolV1WaitingRequest = {})


### Example

```typescript
import {
    AgentAuthProtocol,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AgentAuthProtocol(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Waiting({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AgentAuthProtocolV1WaitingRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<{ [key: string]: any; }>**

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

