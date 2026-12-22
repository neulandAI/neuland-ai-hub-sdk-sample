# Project

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**projectsAddLibraryToProject**](#projectsaddlibrarytoproject) | **POST** /projects/{project_id}/libraries/{library_id} | Add a library to a project|
|[**projectsAddMembers**](#projectsaddmembers) | **POST** /projects/{project_id}/members | Add members to a project|
|[**projectsCreateProject**](#projectscreateproject) | **POST** /projects/ | Create a project|
|[**projectsDeleteMember**](#projectsdeletemember) | **DELETE** /projects/{project_id}/members/{user_id} | Remove a member from a project|
|[**projectsDeleteMembers**](#projectsdeletemembers) | **DELETE** /projects/{project_id}/members | Remove members from a project|
|[**projectsDeleteProject**](#projectsdeleteproject) | **DELETE** /projects/{project_id} | Delete a project|
|[**projectsIsProjectNameFree**](#projectsisprojectnamefree) | **GET** /projects/available | Check if a project name is free|
|[**projectsLeaveProject**](#projectsleaveproject) | **DELETE** /projects/{project_id}/remove/me | Leave a project|
|[**projectsRemoveLibraryFromProject**](#projectsremovelibraryfromproject) | **DELETE** /projects/{project_id}/libraries/{library_id} | Remove a library from a project|
|[**projectsUpdateProject**](#projectsupdateproject) | **PATCH** /projects/{project_id} | Update a project|
|[**projectsUpdateProjectGroups**](#projectsupdateprojectgroups) | **PUT** /projects/{project_id}/groups | Set project group access|

# **projectsAddLibraryToProject**
> ProjectLibrary projectsAddLibraryToProject(requestParameters: ProjectProjectsAddLibraryToProjectRequest)

Enable a library for a project by creating an association.

### Example

```typescript
import {
    Project,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project. (default to undefined)
let libraryId: string; //Public id of the library to enable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsAddLibraryToProject({
    projectId,
    libraryId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsAddLibraryToProjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**string**] | Public id of the project. | defaults to undefined|
| **libraryId** | [**string**] | Public id of the library to enable. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ProjectLibrary**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Current user lacks access to the library or the project. |  -  |
|**404** | Library or project not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsAddMembers**
> Array<ProjectMemberOut> projectsAddMembers(requestParameters: ProjectProjectsAddMembersRequest)

Add one or more members to a project (project owner only).

### Example

```typescript
import {
    Project,
    Configuration,
    ProjectMemberBulkIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project to add members to. (default to undefined)
let projectMemberBulkIn: ProjectMemberBulkIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsAddMembers({
    projectId,
    projectMemberBulkIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsAddMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectMemberBulkIn** | **ProjectMemberBulkIn**|  | |
| **projectId** | [**string**] | Public id of the project to add members to. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ProjectMemberOut>**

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
|**403** | Current user is not an owner of the project. |  -  |
|**404** | No project exists with the given id. |  -  |
|**422** | A tier is not grantable (&#x60;owner&#x60; moves only by succession), or the batch would demote the last owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsCreateProject**
> Project projectsCreateProject(requestParameters: ProjectProjectsCreateProjectRequest)

Create a project and add the current user as its owner.

### Example

```typescript
import {
    Project,
    Configuration,
    ProjectIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectIn: ProjectIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsCreateProject({
    projectIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsCreateProjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectIn** | **ProjectIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Project**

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

# **projectsDeleteMember**
> projectsDeleteMember(requestParameters: ProjectProjectsDeleteMemberRequest)

Remove a single member from a project (project owner only).

### Example

```typescript
import {
    Project,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project to remove the member from. (default to undefined)
let userId: string; //Public id of the user to remove. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsDeleteMember({
    projectId,
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsDeleteMemberRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**string**] | Public id of the project to remove the member from. | defaults to undefined|
| **userId** | [**string**] | Public id of the user to remove. | defaults to undefined|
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
|**403** | Current user is not an owner of the project. |  -  |
|**404** | Project not found, or the user is not a member of it. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsDeleteMembers**
> projectsDeleteMembers(requestParameters: ProjectProjectsDeleteMembersRequest)

Remove multiple members from a project (project owner only).

### Example

```typescript
import {
    Project,
    Configuration,
    ProjectMemberBulkDelete
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project to remove members from. (default to undefined)
let projectMemberBulkDelete: ProjectMemberBulkDelete; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsDeleteMembers({
    projectId,
    projectMemberBulkDelete,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsDeleteMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectMemberBulkDelete** | **ProjectMemberBulkDelete**|  | |
| **projectId** | [**string**] | Public id of the project to remove members from. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Current user is not an owner of the project. |  -  |
|**404** | Project not found, or a user is not a member of it. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsDeleteProject**
> projectsDeleteProject(requestParameters: ProjectProjectsDeleteProjectRequest)

Permanently delete a project (project owner only).

### Example

```typescript
import {
    Project,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsDeleteProject({
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsDeleteProjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**string**] | Public id of the project to delete. | defaults to undefined|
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
|**403** | Current user is not an owner of the project. |  -  |
|**404** | No project exists with the given id. |  -  |
|**503** | A running turn in one of its chats could not be stopped; nothing was deleted. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsIsProjectNameFree**
> boolean projectsIsProjectNameFree(requestParameters: ProjectProjectsIsProjectNameFreeRequest)

Return true if no project in the caller\'s tenant already uses the name.

### Example

```typescript
import {
    Project,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let name: string; //Project name to check for availability. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsIsProjectNameFree({
    name,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsIsProjectNameFreeRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **name** | [**string**] | Project name to check for availability. | defaults to undefined|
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

# **projectsLeaveProject**
> projectsLeaveProject(requestParameters: ProjectProjectsLeaveProjectRequest)

Remove the current user from a project they belong to.

### Example

```typescript
import {
    Project,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project to leave. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsLeaveProject({
    projectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsLeaveProjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**string**] | Public id of the project to leave. | defaults to undefined|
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
|**400** | Access is granted through a group and cannot be removed here. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Current user is not a member of the project. |  -  |
|**404** | Project not found, or the user is not a member of it. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsRemoveLibraryFromProject**
> projectsRemoveLibraryFromProject(requestParameters: ProjectProjectsRemoveLibraryFromProjectRequest)

Disable a library for a project by deleting the association.

### Example

```typescript
import {
    Project,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project. (default to undefined)
let libraryId: string; //Public id of the library to disable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsRemoveLibraryFromProject({
    projectId,
    libraryId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsRemoveLibraryFromProjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectId** | [**string**] | Public id of the project. | defaults to undefined|
| **libraryId** | [**string**] | Public id of the library to disable. | defaults to undefined|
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
|**403** | Current user is not a member of the project. |  -  |
|**404** | No project exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsUpdateProject**
> Project projectsUpdateProject(requestParameters: ProjectProjectsUpdateProjectRequest)

Update an existing project\'s fields.  The briefing is written like an agent\'s instructions: by the project\'s owner or any editor, directly or through a group. Every other field is the owner\'s, so a request that sets one is the owner\'s alone, briefing included.

### Example

```typescript
import {
    Project,
    Configuration,
    ProjectUpdate
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project to update. (default to undefined)
let projectUpdate: ProjectUpdate; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsUpdateProject({
    projectId,
    projectUpdate,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsUpdateProjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectUpdate** | **ProjectUpdate**|  | |
| **projectId** | [**string**] | Public id of the project to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Project**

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
|**403** | Current user is not an owner of the project, or, for a request that only sets the briefing, neither its owner nor an editor. |  -  |
|**404** | No project exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **projectsUpdateProjectGroups**
> Array<ProjectGroupOut> projectsUpdateProjectGroups(requestParameters: ProjectProjectsUpdateProjectGroupsRequest)

Grant or update project access for user groups (replaces the current set).  A group is granted as a project member (`viewer`).

### Example

```typescript
import {
    Project,
    Configuration,
    ProjectGroupsIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Project(configuration);

let projectId: string; //Public id of the project. (default to undefined)
let projectGroupsIn: ProjectGroupsIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.projectsUpdateProjectGroups({
    projectId,
    projectGroupsIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ProjectProjectsUpdateProjectGroupsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **projectGroupsIn** | **ProjectGroupsIn**|  | |
| **projectId** | [**string**] | Public id of the project. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ProjectGroupOut>**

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
|**403** | Current user is not an owner of the project. |  -  |
|**404** | Project does not exist, or one or more groups not found. |  -  |
|**409** | A member a dropped group alone admitted has chats in the project and nobody is left to take them over. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

