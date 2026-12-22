# AppRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1GetApp**](#v1getapp) | **GET** /v1/read/apps/{public_id} | One app, if the caller may read it|
|[**v1ListApps**](#v1listapps) | **GET** /v1/read/apps | List the apps the caller may read|

# **v1GetApp**
> any v1GetApp(requestParameters: AppReadV1GetAppRequest)

The app with the caller\'s tier and the creator\'s display name.

### Example

```typescript
import {
    AppRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AppRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetApp({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AppReadV1GetAppRequest`).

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

# **v1ListApps**
> any v1ListApps(requestParameters: AppReadV1ListAppsRequest = {})

Visible apps with the caller\'s tier and the creator\'s display name.

### Example

```typescript
import {
    AppRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AppRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let id: number; //Only this numeric app id. (optional) (default to undefined)
let nativeAppId: number; //Only the native app with this id. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 200)
let offset: number; //Rows to skip. (optional) (default to 0)
let count: boolean; //Return only {\'count\': n} for the same filters. (optional) (default to false)
let withAccess: boolean; //Embed each app\'s access matrix (users, groups). (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListApps({
    search,
    id,
    nativeAppId,
    limit,
    offset,
    count,
    withAccess,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AppReadV1ListAppsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **id** | [**number**] | Only this numeric app id. | (optional) defaults to undefined|
| **nativeAppId** | [**number**] | Only the native app with this id. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 200|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
| **count** | [**boolean**] | Return only {\&#39;count\&#39;: n} for the same filters. | (optional) defaults to false|
| **withAccess** | [**boolean**] | Embed each app\&#39;s access matrix (users, groups). | (optional) defaults to false|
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

