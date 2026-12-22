# SharepointV1

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**sharepointv1Capabilities**](#sharepointv1capabilities) | **GET** /integrations/sharepoint/v1/capabilities | Get data source capabilities|
|[**sharepointv1GetItemInfo**](#sharepointv1getiteminfo) | **GET** /integrations/sharepoint/v1/drives/{drive_id}/items/{drive_item_id} | Get a drive item|
|[**sharepointv1GetUserInfo**](#sharepointv1getuserinfo) | **GET** /integrations/sharepoint/v1/me | Get connected user profile|
|[**sharepointv1IsConnected**](#sharepointv1isconnected) | **GET** /integrations/sharepoint/v1/connected | Check connection status|
|[**sharepointv1ListChildren**](#sharepointv1listchildren) | **GET** /integrations/sharepoint/v1/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item|
|[**sharepointv1ListDrives**](#sharepointv1listdrives) | **GET** /integrations/sharepoint/v1/sites/{site_id}/drives | List drives in a site|
|[**sharepointv1ListRoots**](#sharepointv1listroots) | **GET** /integrations/sharepoint/v1/roots | List top-level browse entries|

# **sharepointv1Capabilities**
> DataSourceCapabilities sharepointv1Capabilities(requestParameters: SharepointV1Sharepointv1CapabilitiesRequest = {})

Return the browse-hierarchy metadata (root kind, depth, max filesize) for this source.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1Capabilities({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharepointV1Sharepointv1CapabilitiesRequest`).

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

# **sharepointv1GetItemInfo**
> DataSourceItemModel sharepointv1GetItemInfo(requestParameters: SharepointV1Sharepointv1GetItemInfoRequest)

Fetch a single drive item\'s metadata, with imported flag/count.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let driveId: string; //Id of the drive. (default to undefined)
let driveItemId: string; //Id of the item. (default to undefined)
let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1GetItemInfo({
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

Pass these as properties of one request object (`SharepointV1Sharepointv1GetItemInfoRequest`).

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

# **sharepointv1GetUserInfo**
> DataSourceUserModel sharepointv1GetUserInfo(requestParameters: SharepointV1Sharepointv1GetUserInfoRequest = {})

Return the current user\'s profile on the data source.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1GetUserInfo({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharepointV1Sharepointv1GetUserInfoRequest`).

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

# **sharepointv1IsConnected**
> boolean sharepointv1IsConnected(requestParameters: SharepointV1Sharepointv1IsConnectedRequest = {})

Report whether the current user has granted consent to browse this source.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1IsConnected({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharepointV1Sharepointv1IsConnectedRequest`).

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

# **sharepointv1ListChildren**
> Array<DataSourceItemModel> sharepointv1ListChildren(requestParameters: SharepointV1Sharepointv1ListChildrenRequest)

List the immediate children of a drive item, with imported flags/counts.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let driveId: string; //Id of the drive. (default to undefined)
let driveItemId: string; //Id of the folder item, or \'root\'. (default to undefined)
let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let recursive: boolean; //Recurse into subfolders and return all descendant files. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1ListChildren({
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

Pass these as properties of one request object (`SharepointV1Sharepointv1ListChildrenRequest`).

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

# **sharepointv1ListDrives**
> Array<DataSourceDriveModel> sharepointv1ListDrives(requestParameters: SharepointV1Sharepointv1ListDrivesRequest)

List drives under a site, with imported counts per drive.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let siteId: string; //Id of the site to list drives for. (default to undefined)
let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1ListDrives({
    siteId,
    chatId,
    libraryId,
    assistantId,
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharepointV1Sharepointv1ListDrivesRequest`).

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

# **sharepointv1ListRoots**
> ResponseSharepointv1ListRoots sharepointv1ListRoots(requestParameters: SharepointV1Sharepointv1ListRootsRequest = {})

List the top-level browse entries (sites or drives), with imported counts.

### Example

```typescript
import {
    SharepointV1,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new SharepointV1(configuration);

let chatId: string; //Scope imported counts to this chat. (optional) (default to undefined)
let libraryId: string; //Scope imported counts to this library. (optional) (default to undefined)
let assistantId: string; //Scope imported counts to this assistant. (optional) (default to undefined)
let projectId: string; //Scope imported counts to this project. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.sharepointv1ListRoots({
    chatId,
    libraryId,
    assistantId,
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharepointV1Sharepointv1ListRootsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | Scope imported counts to this chat. | (optional) defaults to undefined|
| **libraryId** | [**string**] | Scope imported counts to this library. | (optional) defaults to undefined|
| **assistantId** | [**string**] | Scope imported counts to this assistant. | (optional) defaults to undefined|
| **projectId** | [**string**] | Scope imported counts to this project. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ResponseSharepointv1ListRoots**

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

