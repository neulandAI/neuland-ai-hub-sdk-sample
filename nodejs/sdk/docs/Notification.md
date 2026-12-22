# Notification

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1GetTenantEmailDelay**](#v1gettenantemaildelay) | **GET** /v1/notifications/tenant-email-delay | Get Tenant Email Delay|
|[**v1GetTenantPreferences**](#v1gettenantpreferences) | **GET** /v1/notifications/tenant-preferences | Get Tenant Preferences|
|[**v1PutTenantEmailDelay**](#v1puttenantemaildelay) | **PUT** /v1/notifications/tenant-email-delay | Put Tenant Email Delay|
|[**v1PutTenantPreferences**](#v1puttenantpreferences) | **PUT** /v1/notifications/tenant-preferences | Put Tenant Preferences|

# **v1GetTenantEmailDelay**
> EmailDelayOut v1GetTenantEmailDelay(requestParameters: NotificationV1GetTenantEmailDelayRequest = {})


### Example

```typescript
import {
    Notification,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Notification(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetTenantEmailDelay({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`NotificationV1GetTenantEmailDelayRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**EmailDelayOut**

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

# **v1GetTenantPreferences**
> Array<TenantCellOut> v1GetTenantPreferences(requestParameters: NotificationV1GetTenantPreferencesRequest = {})

Each switch the organisation has, with its default for its users.

### Example

```typescript
import {
    Notification,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Notification(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetTenantPreferences({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`NotificationV1GetTenantPreferencesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<TenantCellOut>**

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

# **v1PutTenantEmailDelay**
> v1PutTenantEmailDelay(requestParameters: NotificationV1PutTenantEmailDelayRequest)

Set the wait for the organisation\'s users who have not chosen their own.

### Example

```typescript
import {
    Notification,
    Configuration,
    EmailDelayIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Notification(configuration);

let emailDelayIn: EmailDelayIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PutTenantEmailDelay({
    emailDelayIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`NotificationV1PutTenantEmailDelayRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **emailDelayIn** | **EmailDelayIn**|  | |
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

# **v1PutTenantPreferences**
> v1PutTenantPreferences(requestParameters: NotificationV1PutTenantPreferencesRequest)

Set the organisation\'s defaults; a locked cell overrides its users\' choice.

### Example

```typescript
import {
    Notification,
    Configuration,
    TenantCellsIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Notification(configuration);

let tenantCellsIn: TenantCellsIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PutTenantPreferences({
    tenantCellsIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`NotificationV1PutTenantPreferencesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantCellsIn** | **TenantCellsIn**|  | |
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

