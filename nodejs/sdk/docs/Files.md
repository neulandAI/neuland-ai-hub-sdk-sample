# Files

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**filesDownloadFile**](#filesdownloadfile) | **GET** /files/{file_id} | Download a file|
|[**filesPresignedFileUrl**](#filespresignedfileurl) | **GET** /files/{file_id}/url | Get a short-lived direct download URL for a file|

# **filesDownloadFile**
> any filesDownloadFile(requestParameters: FilesFilesDownloadFileRequest)

Stream a stored file to authorized callers, honoring byte ranges.  Content-Length + Accept-Ranges are what let <video>/<audio> start playing and seek instead of buffering the whole blob.

### Example

```typescript
import {
    Files,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Files(configuration);

let fileId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.filesDownloadFile({
    fileId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`FilesFilesDownloadFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **fileId** | [**string**] |  | defaults to undefined|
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
|**403** | Caller may not access this file, or an API-key or Entra caller may not download while the tenant\&#39;s downloads are off. |  -  |
|**404** | No file exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **filesPresignedFileUrl**
> DirectFileUrl filesPresignedFileUrl(requestParameters: FilesFilesPresignedFileUrlRequest)

Short-lived read-only URL for streaming media straight from storage. `url` is null for space files, which only the proxied stream can serve.

### Example

```typescript
import {
    Files,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Files(configuration);

let fileId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.filesPresignedFileUrl({
    fileId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`FilesFilesPresignedFileUrlRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **fileId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DirectFileUrl**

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
|**403** | Caller may not access this file, or an API-key or Entra caller may not download while the tenant\&#39;s downloads are off. |  -  |
|**404** | No file exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

