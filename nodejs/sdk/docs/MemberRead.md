# MemberRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListMembers**](#v1listmembers) | **GET** /v1/read/{object_type}/{object_id}/members | List an object\&#39;s members with their tiers|

# **v1ListMembers**
> Array<MemberOut> v1ListMembers(requestParameters: MemberReadV1ListMembersRequest)

Every DIRECT member (users and groups); visible to any member. Inherited access is not listed.

### Example

```typescript
import {
    MemberRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new MemberRead(configuration);

let objectType: string; //One of: assistant, project, library, prompt, workflow, routine, app, chat, collection, space, artifact. (default to undefined)
let objectId: string; //Public id (UUID) of the object; the internal integer id is still accepted. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListMembers({
    objectType,
    objectId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MemberReadV1ListMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **objectType** | [**string**] | One of: assistant, project, library, prompt, workflow, routine, app, chat, collection, space, artifact. | defaults to undefined|
| **objectId** | [**string**] | Public id (UUID) of the object; the internal integer id is still accepted. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<MemberOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**404** | No such object reachable by the caller, or not a member type. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

