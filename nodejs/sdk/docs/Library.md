# Library

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**librariesAddLibraryMembers**](#librariesaddlibrarymembers) | **POST** /libraries/{library_id}/members | Add library members|
|[**librariesDeleteLibrary**](#librariesdeletelibrary) | **DELETE** /libraries/{library_id} | Delete a library|
|[**librariesLeaveLibrary**](#librariesleavelibrary) | **DELETE** /libraries/{library_id}/remove/me | Leave a library|
|[**librariesNewLibrary**](#librariesnewlibrary) | **POST** /libraries/ | Create a library|
|[**librariesRemoveLibraryMembers**](#librariesremovelibrarymembers) | **DELETE** /libraries/{library_id}/members | Remove library members|
|[**librariesRemoveSingleMember**](#librariesremovesinglemember) | **DELETE** /libraries/{library_id}/members/{user_id} | Remove a library member|
|[**librariesUpdateLibrary**](#librariesupdatelibrary) | **PATCH** /libraries/{library_id} | Update a library|
|[**librariesUpdateLibraryGroups**](#librariesupdatelibrarygroups) | **PUT** /libraries/{library_id}/groups | Set library group access|
|[**libraryfoldersCreateFolder**](#libraryfolderscreatefolder) | **POST** /library-folders | Create a library folder|
|[**libraryfoldersDeleteFolder**](#libraryfoldersdeletefolder) | **DELETE** /library-folders/{folder_id} | Delete a library folder|
|[**libraryfoldersFileItem**](#libraryfoldersfileitem) | **PUT** /library-folders/{folder_id}/items/{item_id} | File a library in a library folder|
|[**libraryfoldersUnfileItem**](#libraryfoldersunfileitem) | **DELETE** /library-folders/{folder_id}/items/{item_id} | Take a library out of a library folder|
|[**libraryfoldersUpdateFolder**](#libraryfoldersupdatefolder) | **PATCH** /library-folders/{folder_id} | Rename a library folder or change who sees it|

# **librariesAddLibraryMembers**
> Array<LibraryMemberOut> librariesAddLibraryMembers(requestParameters: LibraryLibrariesAddLibraryMembersRequest)

Add one or more members to the library; owner only.

### Example

```typescript
import {
    Library,
    Configuration,
    LibraryMemberBulkIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library to add members to. (default to undefined)
let libraryMemberBulkIn: LibraryMemberBulkIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesAddLibraryMembers({
    libraryId,
    libraryMemberBulkIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesAddLibraryMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryMemberBulkIn** | **LibraryMemberBulkIn**|  | |
| **libraryId** | [**string**] | Public id of the library to add members to. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<LibraryMemberOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller is not an owner of this library. |  -  |
|**404** | No library exists with the given id. |  -  |
|**422** | A tier is not grantable (&#x60;owner&#x60; moves only by succession), or the batch would demote the last owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesDeleteLibrary**
> librariesDeleteLibrary(requestParameters: LibraryLibrariesDeleteLibraryRequest)

Delete a library; owner only.

### Example

```typescript
import {
    Library,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesDeleteLibrary({
    libraryId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesDeleteLibraryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryId** | [**string**] | Public id of the library to delete. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller is not an owner of this library. |  -  |
|**404** | No library exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesLeaveLibrary**
> librariesLeaveLibrary(requestParameters: LibraryLibrariesLeaveLibraryRequest)

Remove the caller from the library\'s members.

### Example

```typescript
import {
    Library,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library to leave. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesLeaveLibrary({
    libraryId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesLeaveLibraryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryId** | [**string**] | Public id of the library to leave. | defaults to undefined|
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
|**400** | Cannot leave while you are the sole owner of the library, or access is granted through a group. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller is not a member of this library. |  -  |
|**404** | No library exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesNewLibrary**
> Library librariesNewLibrary(requestParameters: LibraryLibrariesNewLibraryRequest)

Create a library owned by the caller in their tenant.

### Example

```typescript
import {
    Library,
    Configuration,
    LibraryIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryIn: LibraryIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesNewLibrary({
    libraryIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesNewLibraryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryIn** | **LibraryIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Library**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesRemoveLibraryMembers**
> librariesRemoveLibraryMembers(requestParameters: LibraryLibrariesRemoveLibraryMembersRequest)

Remove one or more members from the library; owner only.

### Example

```typescript
import {
    Library,
    Configuration,
    LibraryMemberBulkDelete
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library to remove members from. (default to undefined)
let libraryMemberBulkDelete: LibraryMemberBulkDelete; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesRemoveLibraryMembers({
    libraryId,
    libraryMemberBulkDelete,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesRemoveLibraryMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryMemberBulkDelete** | **LibraryMemberBulkDelete**|  | |
| **libraryId** | [**string**] | Public id of the library to remove members from. | defaults to undefined|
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
|**400** | Cannot remove the sole owner of the library. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller is not an owner of this library. |  -  |
|**404** | No library exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesRemoveSingleMember**
> librariesRemoveSingleMember(requestParameters: LibraryLibrariesRemoveSingleMemberRequest)

Remove a member from the library; owner only unless removing yourself.

### Example

```typescript
import {
    Library,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library. (default to undefined)
let userId: string; //Public id of the member to remove. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesRemoveSingleMember({
    libraryId,
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesRemoveSingleMemberRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryId** | [**string**] | Public id of the library. | defaults to undefined|
| **userId** | [**string**] | Public id of the member to remove. | defaults to undefined|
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
|**400** | Cannot remove the sole owner of the library. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller may not remove this member. |  -  |
|**404** | No library exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesUpdateLibrary**
> Library librariesUpdateLibrary(requestParameters: LibraryLibrariesUpdateLibraryRequest)

Update name and/or description of an existing library.

### Example

```typescript
import {
    Library,
    Configuration,
    LibraryUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library to update. (default to undefined)
let libraryUpdateIn: LibraryUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesUpdateLibrary({
    libraryId,
    libraryUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesUpdateLibraryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryUpdateIn** | **LibraryUpdateIn**|  | |
| **libraryId** | [**string**] | Public id of the library to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Library**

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
|**403** | Caller is not a member of this library. |  -  |
|**404** | No library exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **librariesUpdateLibraryGroups**
> Array<LibraryGroupOut> librariesUpdateLibraryGroups(requestParameters: LibraryLibrariesUpdateLibraryGroupsRequest)

Grant or update library access for user groups (replaces the current set).  A group is granted use-only access (`viewer`).

### Example

```typescript
import {
    Library,
    Configuration,
    LibraryGroupsIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let libraryId: string; //Public id of the library. (default to undefined)
let libraryGroupsIn: LibraryGroupsIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.librariesUpdateLibraryGroups({
    libraryId,
    libraryGroupsIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibrariesUpdateLibraryGroupsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryGroupsIn** | **LibraryGroupsIn**|  | |
| **libraryId** | [**string**] | Public id of the library. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<LibraryGroupOut>**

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
|**403** | Caller is not an owner of this library. |  -  |
|**404** | Library does not exist, or one or more groups not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **libraryfoldersCreateFolder**
> LibraryFolder libraryfoldersCreateFolder(requestParameters: LibraryLibraryfoldersCreateFolderRequest)

Create a folder owned by the caller in their tenant.

### Example

```typescript
import {
    Library,
    Configuration,
    FolderIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let folderIn: FolderIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.libraryfoldersCreateFolder({
    folderIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibraryfoldersCreateFolderRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderIn** | **FolderIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**LibraryFolder**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Missing CREATE_LIBRARIES, or MANAGE_TENANT_LIBRARIES for a public folder. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **libraryfoldersDeleteFolder**
> libraryfoldersDeleteFolder(requestParameters: LibraryLibraryfoldersDeleteFolderRequest)

Delete a folder; its creator only. Its items stay, unfiled from it.

### Example

```typescript
import {
    Library,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let folderId: string; //Public id of the library folder. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.libraryfoldersDeleteFolder({
    folderId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibraryfoldersDeleteFolderRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderId** | [**string**] | Public id of the library folder. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Not the folder\&#39;s creator, or missing DELETE_LIBRARIES. |  -  |
|**404** | No library folder with this id the caller can see. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **libraryfoldersFileItem**
> libraryfoldersFileItem(requestParameters: LibraryLibraryfoldersFileItemRequest)

File an item the caller can read in one of their own folders. It moves the caller\'s earlier filing of the item, if any; colleagues\' filings of it stay where they are.

### Example

```typescript
import {
    Library,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let folderId: string; //Public id of the library folder. (default to undefined)
let itemId: string; //Public id of the library to file. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.libraryfoldersFileItem({
    folderId,
    itemId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibraryfoldersFileItemRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderId** | [**string**] | Public id of the library folder. | defaults to undefined|
| **itemId** | [**string**] | Public id of the library to file. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Not the folder\&#39;s creator, or missing EDIT_LIBRARIES. |  -  |
|**404** | No library folder with this id the caller can see, or no library with this id the caller can read. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **libraryfoldersUnfileItem**
> libraryfoldersUnfileItem(requestParameters: LibraryLibraryfoldersUnfileItemRequest)

Take an item out of one of the caller\'s folders. Works without access to the item, and on one not in the folder.

### Example

```typescript
import {
    Library,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let folderId: string; //Public id of the library folder. (default to undefined)
let itemId: string; //Public id of the library to file. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.libraryfoldersUnfileItem({
    folderId,
    itemId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibraryfoldersUnfileItemRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderId** | [**string**] | Public id of the library folder. | defaults to undefined|
| **itemId** | [**string**] | Public id of the library to file. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Not the folder\&#39;s creator, or missing EDIT_LIBRARIES. |  -  |
|**404** | No library folder with this id the caller can see. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **libraryfoldersUpdateFolder**
> LibraryFolder libraryfoldersUpdateFolder(requestParameters: LibraryLibraryfoldersUpdateFolderRequest)

Rename a folder or make it public or private; its creator only.

### Example

```typescript
import {
    Library,
    Configuration,
    FolderUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Library(configuration);

let folderId: string; //Public id of the library folder. (default to undefined)
let folderUpdateIn: FolderUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.libraryfoldersUpdateFolder({
    folderId,
    folderUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LibraryLibraryfoldersUpdateFolderRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderUpdateIn** | **FolderUpdateIn**|  | |
| **folderId** | [**string**] | Public id of the library folder. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**LibraryFolder**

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
|**403** | Not the folder\&#39;s creator, missing EDIT_LIBRARIES, or missing MANAGE_TENANT_LIBRARIES to make it public. |  -  |
|**404** | No library folder with this id the caller can see. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

