# AssistantRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1AssistantGroups**](#v1assistantgroups) | **GET** /v1/read/assistants/{public_id}/groups | The assistant\&#39;s group grants|
|[**v1AssistantMembers**](#v1assistantmembers) | **GET** /v1/read/assistants/{public_id}/members | The assistant\&#39;s user members|
|[**v1AssistantVersions**](#v1assistantversions) | **GET** /v1/read/assistants/{public_id}/versions | The assistant\&#39;s version history|
|[**v1GetAssistant**](#v1getassistant) | **GET** /v1/read/assistants/{public_id} | One assistant, if the caller may read it|
|[**v1ListAssistants**](#v1listassistants) | **GET** /v1/read/assistants | List the assistants the caller may read|
|[**v1MyMemberships**](#v1mymemberships) | **GET** /v1/read/assistants/my-memberships | The caller\&#39;s own assistant memberships|
|[**v1RecentlyUsed**](#v1recentlyused) | **GET** /v1/read/assistants/recently-used | Assistants the caller chatted with lately|

# **v1AssistantGroups**
> any v1AssistantGroups(requestParameters: AssistantReadV1AssistantGroupsRequest)

The groups with a grant on it; needs a grant, not just tenant sharing.

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1AssistantGroups({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1AssistantGroupsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AssistantMembers**
> any v1AssistantMembers(requestParameters: AssistantReadV1AssistantMembersRequest)

The user members and how each joined; needs a grant, not just tenant sharing.

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1AssistantMembers({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1AssistantMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1AssistantVersions**
> Array<AssistantVersionOut> v1AssistantVersions(requestParameters: AssistantReadV1AssistantVersionsRequest)

Newest first, each with its model\'s name; for the creator and editors, who may restore one. Seeing the whole tenant is not enough.

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1AssistantVersions({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1AssistantVersionsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<AssistantVersionOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1GetAssistant**
> any v1GetAssistant(requestParameters: AssistantReadV1GetAssistantRequest)

The assistant with the caller\'s tier; tenant sharing is enough to read it.

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetAssistant({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1GetAssistantRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ListAssistants**
> any v1ListAssistants(requestParameters: AssistantReadV1ListAssistantsRequest = {})

Assistants the caller holds a grant on, with the caller\'s tier, ordered by `sort` (newest first by default).

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let id: Array<number>; //Only these numeric ids. (optional) (default to undefined)
let ownership: 'all' | 'mine' | 'shared'; //mine: made by the caller and not installed from the marketplace; shared: everything else. (optional) (default to undefined)
let tagId: Array<number>; //Only assistants with any of these tags. (optional) (default to undefined)
let hideDeleting: boolean; //Leave out assistants that are being deleted. (optional) (default to false)
let sort: 'recently_used' | 'recently_created' | 'recently_updated' | 'name_asc' | 'name_desc'; //recently_used: caller\'s latest chat, then last update; recently_created (default); recently_updated; name_asc; name_desc. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 200)
let offset: number; //Rows to skip. (optional) (default to 0)
let count: boolean; //Return only {\'count\': n} for the same filters. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListAssistants({
    search,
    id,
    ownership,
    tagId,
    hideDeleting,
    sort,
    limit,
    offset,
    count,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1ListAssistantsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **id** | **Array&lt;number&gt;** | Only these numeric ids. | (optional) defaults to undefined|
| **ownership** | [**&#39;all&#39; | &#39;mine&#39; | &#39;shared&#39;**]**Array<&#39;all&#39; &#124; &#39;mine&#39; &#124; &#39;shared&#39;>** | mine: made by the caller and not installed from the marketplace; shared: everything else. | (optional) defaults to undefined|
| **tagId** | **Array&lt;number&gt;** | Only assistants with any of these tags. | (optional) defaults to undefined|
| **hideDeleting** | [**boolean**] | Leave out assistants that are being deleted. | (optional) defaults to false|
| **sort** | [**&#39;recently_used&#39; | &#39;recently_created&#39; | &#39;recently_updated&#39; | &#39;name_asc&#39; | &#39;name_desc&#39;**]**Array<&#39;recently_used&#39; &#124; &#39;recently_created&#39; &#124; &#39;recently_updated&#39; &#124; &#39;name_asc&#39; &#124; &#39;name_desc&#39;>** | recently_used: caller\&#39;s latest chat, then last update; recently_created (default); recently_updated; name_asc; name_desc. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 200|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
| **count** | [**boolean**] | Return only {\&#39;count\&#39;: n} for the same filters. | (optional) defaults to false|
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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1MyMemberships**
> any v1MyMemberships(requestParameters: AssistantReadV1MyMembershipsRequest = {})

The caller\'s memberships, group-reached agents included: how each was granted, whether it is a tool, and the caller\'s tier.

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1MyMemberships({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1MyMembershipsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1RecentlyUsed**
> any v1RecentlyUsed(requestParameters: AssistantReadV1RecentlyUsedRequest = {})

The caller\'s own newest assistant chats, one row per assistant.

### Example

```typescript
import {
    AssistantRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantRead(configuration);

let limit: number; //Page size, at most 200. (optional) (default to 10)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RecentlyUsed({
    limit,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantReadV1RecentlyUsedRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 10|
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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

