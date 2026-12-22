# OneDrive

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**onedriveCapabilities**](#onedrivecapabilities) | **GET** /integrations/onedrive/capabilities | Get data source capabilities|
|[**onedriveGetItemInfo**](#onedrivegetiteminfo) | **GET** /integrations/onedrive/drives/{drive_id}/items/{drive_item_id} | Get a drive item|
|[**onedriveGetUserInfo**](#onedrivegetuserinfo) | **GET** /integrations/onedrive/me | Get connected user profile|
|[**onedriveIsConnected**](#onedriveisconnected) | **GET** /integrations/onedrive/connected | Check connection status|
|[**onedriveListChildren**](#onedrivelistchildren) | **GET** /integrations/onedrive/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item|
|[**onedriveListDrives**](#onedrivelistdrives) | **GET** /integrations/onedrive/sites/{site_id}/drives | List drives in a site|
|[**onedriveListRoots**](#onedrivelistroots) | **GET** /integrations/onedrive/roots | List top-level browse entries|

# **onedriveCapabilities**
> DataSourceCapabilities onedriveCapabilities(requestParameters: OneDriveOnedriveCapabilitiesRequest = {})

Return the browse-hierarchy metadata (root kind, depth, max filesize) for this source.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveCapabilities({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveCapabilitiesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DataSourceCapabilities**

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

# **onedriveGetItemInfo**
> DataSourceItemModel onedriveGetItemInfo(requestParameters: OneDriveOnedriveGetItemInfoRequest)

Fetch a single drive item\'s metadata, with imported flag/count.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let driveId: string; //Id of the drive. (default to undefined)
let driveItemId: string; //Id of the item. (default to undefined)
let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveGetItemInfo({
    driveId,
    driveItemId,
    chatId,
    libraryId,
    assistantId,
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveGetItemInfoRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **driveId** | [**string**] | Id of the drive. | defaults to undefined|
| **driveItemId** | [**string**] | Id of the item. | defaults to undefined|
| **chatId** | [**string**] | Scope imported counts to this chat. | (optional) defaults to undefined|
| **libraryId** | [**string**] | Scope imported counts to this library. | (optional) defaults to undefined|
| **assistantId** | [**string**] | Scope imported counts to this assistant. | (optional) defaults to undefined|
| **projectId** | [**string**] | Scope imported counts to this project. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DataSourceItemModel**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing authentication or connector consent required. |  -  |
|**403** | Connector token lacks the required permissions, or the site is not allowed for the tenant (sharepoint). |  -  |
|**404** | No drive or item exists with the given ids. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **onedriveGetUserInfo**
> DataSourceUserModel onedriveGetUserInfo(requestParameters: OneDriveOnedriveGetUserInfoRequest = {})

Return the current user\'s profile on the data source.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveGetUserInfo({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveGetUserInfoRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DataSourceUserModel**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing authentication or connector consent required. |  -  |
|**403** | Connector token lacks the required permissions. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **onedriveIsConnected**
> boolean onedriveIsConnected(requestParameters: OneDriveOnedriveIsConnectedRequest = {})

Report whether the current user has granted consent to browse this source.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveIsConnected({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveIsConnectedRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**boolean**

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

# **onedriveListChildren**
> Array<DataSourceItemModel> onedriveListChildren(requestParameters: OneDriveOnedriveListChildrenRequest)

List the immediate children of a drive item, with imported flags/counts.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let driveId: string; //Id of the drive. (default to undefined)
let driveItemId: string; //Id of the folder item, or \'root\'. (default to undefined)
let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let recursive: boolean; //Recurse into subfolders and return all descendant files. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveListChildren({
    driveId,
    driveItemId,
    chatId,
    libraryId,
    assistantId,
    projectId,
    recursive,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveListChildrenRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **driveId** | [**string**] | Id of the drive. | defaults to undefined|
| **driveItemId** | [**string**] | Id of the folder item, or \&#39;root\&#39;. | defaults to undefined|
| **chatId** | [**string**] | Scope imported counts to this chat. | (optional) defaults to undefined|
| **libraryId** | [**string**] | Scope imported counts to this library. | (optional) defaults to undefined|
| **assistantId** | [**string**] | Scope imported counts to this assistant. | (optional) defaults to undefined|
| **projectId** | [**string**] | Scope imported counts to this project. | (optional) defaults to undefined|
| **recursive** | [**boolean**] | Recurse into subfolders and return all descendant files. | (optional) defaults to false|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<DataSourceItemModel>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing authentication or connector consent required. |  -  |
|**403** | Connector token lacks the required permissions, or the site is not allowed for the tenant (sharepoint). |  -  |
|**404** | No drive or item exists with the given ids. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **onedriveListDrives**
> Array<DataSourceDriveModel> onedriveListDrives(requestParameters: OneDriveOnedriveListDrivesRequest)

List drives under a site, with imported counts per drive.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let siteId: string; //Id of the site to list drives for. (default to undefined)
let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveListDrives({
    siteId,
    chatId,
    libraryId,
    assistantId,
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveListDrivesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **siteId** | [**string**] | Id of the site to list drives for. | defaults to undefined|
| **chatId** | [**string**] | Scope imported counts to this chat. | (optional) defaults to undefined|
| **libraryId** | [**string**] | Scope imported counts to this library. | (optional) defaults to undefined|
| **assistantId** | [**string**] | Scope imported counts to this assistant. | (optional) defaults to undefined|
| **projectId** | [**string**] | Scope imported counts to this project. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<DataSourceDriveModel>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing authentication or connector consent required. |  -  |
|**403** | Connector token lacks the required permissions, or the site is not allowed for the tenant (sharepoint). |  -  |
|**404** | No site exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **onedriveListRoots**
> ResponseOnedriveListRoots onedriveListRoots(requestParameters: OneDriveOnedriveListRootsRequest = {})

List the top-level browse entries (sites or drives), with imported counts.

### Example

```typescript
import {
    OneDrive,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new OneDrive(configuration);

let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.onedriveListRoots({
    chatId,
    libraryId,
    assistantId,
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`OneDriveOnedriveListRootsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | Scope imported counts to this chat. | (optional) defaults to undefined|
| **libraryId** | [**string**] | Scope imported counts to this library. | (optional) defaults to undefined|
| **assistantId** | [**string**] | Scope imported counts to this assistant. | (optional) defaults to undefined|
| **projectId** | [**string**] | Scope imported counts to this project. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ResponseOnedriveListRoots**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing authentication or connector consent required. |  -  |
|**403** | Connector token lacks the required permissions. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

