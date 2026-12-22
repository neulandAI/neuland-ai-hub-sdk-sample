# ProjectRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1GetProject**](#v1getproject) | **GET** /v1/read/projects/{public_id} | One project, if the caller may read it|
|[**v1ListProjects**](#v1listprojects) | **GET** /v1/read/projects | List the projects the caller may read|

# **v1GetProject**
> any v1GetProject(requestParameters: ProjectReadV1GetProjectRequest)

The project row plus the caller\'s tier and its linked library ids.

### Example

```typescript
import {
    ProjectRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ProjectRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetProject({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectReadV1GetProjectRequest`).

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

# **v1ListProjects**
> any v1ListProjects(requestParameters: ProjectReadV1ListProjectsRequest = {})

Visible projects with the caller\'s tier and their chat and document counts, ordered by `sort` (newest first by default).

### Example

```typescript
import {
    ProjectRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ProjectRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let id: Array<number>; //Only these numeric ids. (optional) (default to undefined)
let ownership: 'all' | 'mine' | 'shared'; //mine: created by the caller; shared: created by others. (optional) (default to undefined)
let createdFrom: string; //Only projects created at or after this time. (optional) (default to undefined)
let createdTo: string; //Only projects created at or before this time. (optional) (default to undefined)
let sort: 'recently_used' | 'recently_created' | 'most_documents' | 'name_asc'; //recently_used: latest chat activity, else creation; recently_created: newest first; most_documents; name_asc. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 50)
let offset: number; //Rows to skip. (optional) (default to 0)
let count: boolean; //Return only {\'count\': n} for the same filters. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListProjects({
    search,
    id,
    ownership,
    createdFrom,
    createdTo,
    sort,
    limit,
    offset,
    count,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectReadV1ListProjectsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **id** | **Array&lt;number&gt;** | Only these numeric ids. | (optional) defaults to undefined|
| **ownership** | [**&#39;all&#39; | &#39;mine&#39; | &#39;shared&#39;**]**Array<&#39;all&#39; &#124; &#39;mine&#39; &#124; &#39;shared&#39;>** | mine: created by the caller; shared: created by others. | (optional) defaults to undefined|
| **createdFrom** | [**string**] | Only projects created at or after this time. | (optional) defaults to undefined|
| **createdTo** | [**string**] | Only projects created at or before this time. | (optional) defaults to undefined|
| **sort** | [**&#39;recently_used&#39; | &#39;recently_created&#39; | &#39;most_documents&#39; | &#39;name_asc&#39;**]**Array<&#39;recently_used&#39; &#124; &#39;recently_created&#39; &#124; &#39;most_documents&#39; &#124; &#39;name_asc&#39;>** | recently_used: latest chat activity, else creation; recently_created: newest first; most_documents; name_asc. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 50|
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

