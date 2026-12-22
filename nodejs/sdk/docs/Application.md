# Application

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**applicationsUpdateGroupMembership**](#applicationsupdategroupmembership) | **PUT** /applications/group/access | Set application access for a user group|
|[**applicationsUpdateUserMembership**](#applicationsupdateusermembership) | **PUT** /applications/user/access | Set application access for users|

# **applicationsUpdateGroupMembership**
> Array<ApplicationGroupOut> applicationsUpdateGroupMembership(requestParameters: ApplicationApplicationsUpdateGroupMembershipRequest)

Grant or update application access for a user group (tenant admin only).

### Example

```typescript
import {
    Application,
    Configuration,
    GroupAppAccessIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Application(configuration);

let groupAppAccessIn: GroupAppAccessIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.applicationsUpdateGroupMembership({
    groupAppAccessIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ApplicationApplicationsUpdateGroupMembershipRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupAppAccessIn** | **GroupAppAccessIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ApplicationGroupOut>**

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
|**404** | Application not found, or one or more groups not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **applicationsUpdateUserMembership**
> Array<ApplicationMemberOut> applicationsUpdateUserMembership(requestParameters: ApplicationApplicationsUpdateUserMembershipRequest)

Grant or update application access for a list of users (tenant admin only).

### Example

```typescript
import {
    Application,
    Configuration,
    ApplicationAccessIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Application(configuration);

let applicationAccessIn: ApplicationAccessIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.applicationsUpdateUserMembership({
    applicationAccessIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ApplicationApplicationsUpdateUserMembershipRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **applicationAccessIn** | **ApplicationAccessIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ApplicationMemberOut>**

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
|**404** | No application exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

