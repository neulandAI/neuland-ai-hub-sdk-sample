# Spaces

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ArchiveSelectedSpaceFiles**](#v1archiveselectedspacefiles) | **POST** /v1/spaces/{space_id}/files/archive-selection | Download an archive of selected workspace paths|
|[**v1ArchiveSpaceFile**](#v1archivespacefile) | **GET** /v1/spaces/{space_id}/files/archive | Download a workspace folder as a zip|
|[**v1ConvertSpaceFile**](#v1convertspacefile) | **POST** /v1/spaces/{space_id}/files/convert | Render a workspace page or Markdown file to PDF|
|[**v1CreateSpaceFileComment**](#v1createspacefilecomment) | **POST** /v1/spaces/{space_id}/file-comments | Start a comment thread on a passage, or reply to one|
|[**v1DeleteSpaceFile**](#v1deletespacefile) | **DELETE** /v1/spaces/{space_id}/files | Delete a workspace file|
|[**v1DeleteSpaceFileComment**](#v1deletespacefilecomment) | **DELETE** /v1/spaces/{space_id}/file-comments/{comment_id} | Delete a comment you wrote|
|[**v1DownloadSpaceFile**](#v1downloadspacefile) | **GET** /v1/spaces/{space_id}/files/raw | Download a workspace file|
|[**v1EditSpaceFileComment**](#v1editspacefilecomment) | **PATCH** /v1/spaces/{space_id}/file-comments/{comment_id} | Rewrite a comment you wrote, or resolve or reopen a thread by its root|
|[**v1ListSpaceFileComments**](#v1listspacefilecomments) | **GET** /v1/spaces/{space_id}/file-comments | List a file\&#39;s comment threads|
|[**v1ListSpaceFileVersions**](#v1listspacefileversions) | **GET** /v1/spaces/{space_id}/files/history | List the versions kept of a workspace file|
|[**v1ListSpaceFiles**](#v1listspacefiles) | **GET** /v1/spaces/{space_id}/files | List a space\&#39;s workspace files|
|[**v1MoveSpaceFile**](#v1movespacefile) | **POST** /v1/spaces/{space_id}/files/move | Move or rename a workspace file|
|[**v1PreviewSpaceFile**](#v1previewspacefile) | **GET** /v1/spaces/{space_id}/files/preview | Preview a workspace file|
|[**v1RestoreSpaceFile**](#v1restorespacefile) | **POST** /v1/spaces/{space_id}/files/restore | Restore a version of a workspace file|
|[**v1UploadWorkspaceFile**](#v1uploadworkspacefile) | **POST** /v1/spaces/{space_id}/attachments | Upload a file into the workspace|

# **v1ArchiveSelectedSpaceFiles**
> any v1ArchiveSelectedSpaceFiles(requestParameters: SpacesV1ArchiveSelectedSpaceFilesRequest)


### Example

```typescript
import {
    Spaces,
    Configuration,
    ArchiveSelectionBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let archiveSelectionBody: ArchiveSelectionBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ArchiveSelectedSpaceFiles({
    spaceId,
    archiveSelectionBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1ArchiveSelectedSpaceFilesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **archiveSelectionBody** | **ArchiveSelectionBody**|  | |
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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

# **v1ArchiveSpaceFile**
> any v1ArchiveSpaceFile(requestParameters: SpacesV1ArchiveSpaceFileRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let path: string; //Workspace-relative folder path (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ArchiveSpaceFile({
    spaceId,
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1ArchiveSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **path** | [**string**] | Workspace-relative folder path | defaults to undefined|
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

# **v1ConvertSpaceFile**
> any v1ConvertSpaceFile(requestParameters: SpacesV1ConvertSpaceFileRequest)

The PDF behind \"Download as PDF\" for an HTML page or a Markdown file, rendered in the space\'s own sandbox: a page from its path, Markdown from its text. An office file\'s PDF is its preview. nnext refuses a caller who may not write to the space.

### Example

```typescript
import {
    Spaces,
    Configuration,
    ConvertBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let convertBody: ConvertBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ConvertSpaceFile({
    spaceId,
    convertBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1ConvertSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **convertBody** | **ConvertBody**|  | |
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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

# **v1CreateSpaceFileComment**
> { [key: string]: any; } v1CreateSpaceFileComment(requestParameters: SpacesV1CreateSpaceFileCommentRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1CreateSpaceFileComment({
    spaceId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1CreateSpaceFileCommentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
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
|**201** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1DeleteSpaceFile**
> { [key: string]: any; } v1DeleteSpaceFile(requestParameters: SpacesV1DeleteSpaceFileRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let path: string; //Workspace-relative file path (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1DeleteSpaceFile({
    spaceId,
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1DeleteSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **path** | [**string**] | Workspace-relative file path | defaults to undefined|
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

# **v1DeleteSpaceFileComment**
> { [key: string]: any; } v1DeleteSpaceFileComment(requestParameters: SpacesV1DeleteSpaceFileCommentRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let commentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1DeleteSpaceFileComment({
    spaceId,
    commentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1DeleteSpaceFileCommentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **commentId** | [**string**] |  | defaults to undefined|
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

# **v1DownloadSpaceFile**
> any v1DownloadSpaceFile(requestParameters: SpacesV1DownloadSpaceFileRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let path: string; //Workspace-relative file path (default to undefined)
let version: string; //A version from the file\'s history, instead of the file now (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1DownloadSpaceFile({
    spaceId,
    path,
    version,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1DownloadSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **path** | [**string**] | Workspace-relative file path | defaults to undefined|
| **version** | [**string**] | A version from the file\&#39;s history, instead of the file now | (optional) defaults to undefined|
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

# **v1EditSpaceFileComment**
> { [key: string]: any; } v1EditSpaceFileComment(requestParameters: SpacesV1EditSpaceFileCommentRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let commentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1EditSpaceFileComment({
    spaceId,
    commentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1EditSpaceFileCommentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **commentId** | [**string**] |  | defaults to undefined|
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

# **v1ListSpaceFileComments**
> { [key: string]: any; } v1ListSpaceFileComments(requestParameters: SpacesV1ListSpaceFileCommentsRequest)

Roots and replies together, oldest first, plus `can_write`.

### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let path: string; //Workspace-relative file path (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListSpaceFileComments({
    spaceId,
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1ListSpaceFileCommentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **path** | [**string**] | Workspace-relative file path | defaults to undefined|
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

# **v1ListSpaceFileVersions**
> Array<{ [key: string]: any; }> v1ListSpaceFileVersions(requestParameters: SpacesV1ListSpaceFileVersionsRequest)

Newest first, as nnext keeps them: `id`, `size`, `at` (epoch seconds), `reason` and `who` (`{kind: person, id}`, the id a Hub user\'s; `{kind: agent, turn}`; or `{kind: files, source}`). `/files/raw` and `/files/preview` read one by its id.

### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let path: string; //Workspace-relative file path (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListSpaceFileVersions({
    spaceId,
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1ListSpaceFileVersionsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **path** | [**string**] | Workspace-relative file path | defaults to undefined|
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

# **v1ListSpaceFiles**
> Array<{ [key: string]: any; }> v1ListSpaceFiles(requestParameters: SpacesV1ListSpaceFilesRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListSpaceFiles({
    spaceId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1ListSpaceFilesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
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

# **v1MoveSpaceFile**
> { [key: string]: any; } v1MoveSpaceFile(requestParameters: SpacesV1MoveSpaceFileRequest)


### Example

```typescript
import {
    Spaces,
    Configuration,
    MoveBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let moveBody: MoveBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1MoveSpaceFile({
    spaceId,
    moveBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1MoveSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **moveBody** | **MoveBody**|  | |
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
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

# **v1PreviewSpaceFile**
> any v1PreviewSpaceFile(requestParameters: SpacesV1PreviewSpaceFileRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let path: string; //Workspace-relative file path (default to undefined)
let version: string; //A version from the file\'s history, instead of the file now (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PreviewSpaceFile({
    spaceId,
    path,
    version,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1PreviewSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **path** | [**string**] | Workspace-relative file path | defaults to undefined|
| **version** | [**string**] | A version from the file\&#39;s history, instead of the file now | (optional) defaults to undefined|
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

# **v1RestoreSpaceFile**
> { [key: string]: any; } v1RestoreSpaceFile(requestParameters: SpacesV1RestoreSpaceFileRequest)

nnext keeps the file as it is now first, so a restore can be undone by another. It writes the file like an upload does, but adds nothing a plan counts, so a used-up budget does not refuse it.

### Example

```typescript
import {
    Spaces,
    Configuration,
    RestoreBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let restoreBody: RestoreBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RestoreSpaceFile({
    spaceId,
    restoreBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1RestoreSpaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **restoreBody** | **RestoreBody**|  | |
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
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

# **v1UploadWorkspaceFile**
> { [key: string]: any; } v1UploadWorkspaceFile(requestParameters: SpacesV1UploadWorkspaceFileRequest)


### Example

```typescript
import {
    Spaces,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Spaces(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let file: File; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let staged: boolean; // (optional) (default to false)
let onConflict: string; //What a file already at the name gets: `replace` writes over it; `fail` is 409 with nothing written. (optional) (default to 'replace')

const { status, data } = await apiInstance.v1UploadWorkspaceFile({
    spaceId,
    file,
    cookieName,
    staged,
    onConflict
});
```

### Parameters

Pass these as properties of one request object (`SpacesV1UploadWorkspaceFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **file** | [**File**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|
| **staged** | [**boolean**] |  | (optional) defaults to false|
| **onConflict** | [**string**]**Array<&#39;replace&#39; &#124; &#39;fail&#39;>** | What a file already at the name gets: &#x60;replace&#x60; writes over it; &#x60;fail&#x60; is 409 with nothing written. | (optional) defaults to 'replace'|


### Return type

**{ [key: string]: any; }**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

