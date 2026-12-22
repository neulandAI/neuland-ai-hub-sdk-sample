# Settings

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**settingsCurrent**](#settingscurrent) | **GET** /settings/current | Get current tenant settings|
|[**settingsUpdateCurrentSettings**](#settingsupdatecurrentsettings) | **PATCH** /settings/current | Update current tenant settings|
|[**settingsUpdateSettings**](#settingsupdatesettings) | **PATCH** /settings/{settings_id} | Update settings by id|
|[**settingsWebSearchEngines**](#settingswebsearchengines) | **GET** /settings/web-search-engines | List available web search engines|

# **settingsCurrent**
> Settings settingsCurrent(requestParameters: SettingsSettingsCurrentRequest = {})

Get the settings for the current user\'s tenant, creating defaults if absent. Without MANAGE_SETTINGS the admin-only fields come back null.

### Example

```typescript
import {
    Settings,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Settings(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.settingsCurrent({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SettingsSettingsCurrentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Settings**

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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **settingsUpdateCurrentSettings**
> Settings settingsUpdateCurrentSettings(requestParameters: SettingsSettingsUpdateCurrentSettingsRequest)

Update the settings for the current user\'s tenant (tenant admin only).

### Example

```typescript
import {
    Settings,
    Configuration,
    SettingsIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Settings(configuration);

let settingsIn: SettingsIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.settingsUpdateCurrentSettings({
    settingsIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SettingsSettingsUpdateCurrentSettingsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **settingsIn** | **SettingsIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Settings**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Tenant admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **settingsUpdateSettings**
> Settings settingsUpdateSettings(requestParameters: SettingsSettingsUpdateSettingsRequest)

Update a tenant\'s settings by id (tenant admin; some fields superadmin-only).

### Example

```typescript
import {
    Settings,
    Configuration,
    SettingsIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Settings(configuration);

let settingsId: string; //Public id of the settings record to update. (default to undefined)
let settingsIn: SettingsIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.settingsUpdateSettings({
    settingsId,
    settingsIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SettingsSettingsUpdateSettingsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **settingsIn** | **SettingsIn**|  | |
| **settingsId** | [**string**] | Public id of the settings record to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Settings**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Tenant admin privileges required, or superadmin required to change protected fields. |  -  |
|**404** | No settings record exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **settingsWebSearchEngines**
> Array<string | null> settingsWebSearchEngines(requestParameters: SettingsSettingsWebSearchEnginesRequest = {})

List the web search engines a tenant can use on this deployment.

### Example

```typescript
import {
    Settings,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Settings(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.settingsWebSearchEngines({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SettingsSettingsWebSearchEnginesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<string | null>**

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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

