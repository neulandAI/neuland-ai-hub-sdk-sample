# Sharing

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListGrants**](#v1listgrants) | **GET** /v1/share/{object_type}/{object_id}/grants | List an object\&#39;s grants|
|[**v1ShareObject**](#v1shareobject) | **PUT** /v1/share/{object_type}/{object_id}/grants | Share an object|
|[**v1ShareableTypes**](#v1shareabletypes) | **GET** /v1/share/types | The types that can be shared|
|[**v1UnshareObject**](#v1unshareobject) | **DELETE** /v1/share/{object_type}/{object_id}/grants | Stop sharing an object|

# **v1ListGrants**
> Array<GrantOut> v1ListGrants(requestParameters: SharingV1ListGrantsRequest)

Every DIRECT grant, for whoever may share the object. Inherited access is not listed.

### Example

```typescript
import {
    Sharing,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Sharing(configuration);

let objectType: string; //One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. (default to undefined)
let objectId: string; //Public id (UUID) of the object; the internal integer id is still accepted. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListGrants({
    objectType,
    objectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharingV1ListGrantsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **objectType** | [**string**] | One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. | defaults to undefined|
| **objectId** | [**string**] | Public id (UUID) of the object; the internal integer id is still accepted. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<GrantOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**403** | Caller may not share the object. |  -  |
|**404** | No such object, or not shareable. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ShareObject**
> GrantOut v1ShareObject(requestParameters: SharingV1ShareObjectRequest)

Give a user or group a tier. Replaces any tier already held.

### Example

```typescript
import {
    Sharing,
    Configuration,
    GrantIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Sharing(configuration);

let objectType: string; //One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. (default to undefined)
let objectId: string; //Public id (UUID) of the object; the internal integer id is still accepted. (default to undefined)
let grantIn: GrantIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ShareObject({
    objectType,
    objectId,
    grantIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharingV1ShareObjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **grantIn** | **GrantIn**|  | |
| **objectType** | [**string**] | One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. | defaults to undefined|
| **objectId** | [**string**] | Public id (UUID) of the object; the internal integer id is still accepted. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**GrantOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**403** | The caller may not share the object, or an editor touched an owner\&#39;s access (on an artifact, also granted editor or touched an editor\&#39;s access). |  -  |
|**404** | No such object, or no such grantee in its tenant. |  -  |
|**422** | Role is not grantable, the grantee already owns it, or the grant would demote the object\&#39;s last owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ShareableTypes**
> Array<ShareableTypeOut> v1ShareableTypes(requestParameters: SharingV1ShareableTypesRequest = {})

Every type the sharing routes give access to.

### Example

```typescript
import {
    Sharing,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Sharing(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ShareableTypes({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharingV1ShareableTypesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ShareableTypeOut>**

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

# **v1UnshareObject**
> v1UnshareObject(requestParameters: SharingV1UnshareObjectRequest)

Remove every tier a user or group holds, for whoever may share the object.

### Example

```typescript
import {
    Sharing,
    Configuration,
    SubjectRef
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Sharing(configuration);

let objectType: string; //One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. (default to undefined)
let objectId: string; //Public id (UUID) of the object; the internal integer id is still accepted. (default to undefined)
let subjectRef: SubjectRef; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1UnshareObject({
    objectType,
    objectId,
    subjectRef,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`SharingV1UnshareObjectRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **subjectRef** | **SubjectRef**|  | |
| **objectType** | [**string**] | One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. | defaults to undefined|
| **objectId** | [**string**] | Public id (UUID) of the object; the internal integer id is still accepted. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**403** | The caller may not share the object, or an editor touched an owner\&#39;s access (on an artifact, also granted editor or touched an editor\&#39;s access). |  -  |
|**404** | No such object, or no such grantee in its tenant. |  -  |
|**422** | The subject is the object\&#39;s last owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

