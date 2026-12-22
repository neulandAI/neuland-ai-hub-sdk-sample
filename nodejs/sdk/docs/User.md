# User

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**usersActivateUser**](#usersactivateuser) | **POST** /users/{user_id}/activate | Activate a user|
|[**usersCreateGroup**](#userscreategroup) | **POST** /users/groups | Create a user group|
|[**usersCreateUser**](#userscreateuser) | **POST** /users/ | Create a user|
|[**usersDeactivateUser**](#usersdeactivateuser) | **POST** /users/{user_id}/deactivate | Deactivate a user|
|[**usersDeleteGroup**](#usersdeletegroup) | **DELETE** /users/groups/{group_id} | Delete a user group|
|[**usersDeleteUser**](#usersdeleteuser) | **DELETE** /users/{user_id} | Delete a user|
|[**usersGetMyself**](#usersgetmyself) | **GET** /users/me | Get current user|
|[**usersResetSsoIdentityRoute**](#usersresetssoidentityroute) | **POST** /users/{user_id}/reset-sso-identity | Reset a user\&#39;s sign-in identity so the next SSO login links by email|
|[**usersSyncExternalGroup**](#userssyncexternalgroup) | **POST** /users/groups/{group_id}/sync | Sync an external group\&#39;s members|
|[**usersUpdateGroup**](#usersupdategroup) | **PATCH** /users/groups/{group_id} | Update a user group|
|[**usersUpdateUser**](#usersupdateuser) | **PATCH** /users/{user_id} | Update a user|
|[**usersUpsertMembers**](#usersupsertmembers) | **PUT** /users/members/{group_id} | Set user group members|

# **usersActivateUser**
> UserOut usersActivateUser(requestParameters: UserUsersActivateUserRequest)

Re-activate a user so they can authenticate again.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let userId: string; //Public id of the user to activate. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersActivateUser({
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersActivateUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**string**] | Public id of the user to activate. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserOut**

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
|**403** | Administrator privileges required for the user\&#39;s tenant. |  -  |
|**404** | No user exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersCreateGroup**
> UserGroup usersCreateGroup(requestParameters: UserUsersCreateGroupRequest)

Create a new user group

### Example

```typescript
import {
    User,
    Configuration,
    GroupIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let groupIn: GroupIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersCreateGroup({
    groupIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersCreateGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupIn** | **GroupIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserGroup**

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
|**403** | Administrator privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersCreateUser**
> UserOut usersCreateUser(requestParameters: UserUsersCreateUserRequest)

Create a user in the caller\'s (or specified) tenant and send a confirmation email.

### Example

```typescript
import {
    User,
    Configuration,
    UserIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let userIn: UserIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersCreateUser({
    userIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersCreateUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userIn** | **UserIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserOut**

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
|**403** | Administrator privileges required for the target tenant or flags. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersDeactivateUser**
> UserOut usersDeactivateUser(requestParameters: UserUsersDeactivateUserRequest)

Deactivate a user so they can no longer authenticate; you cannot deactivate yourself.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let userId: string; //Public id of the user to deactivate. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersDeactivateUser({
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersDeactivateUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**string**] | Public id of the user to deactivate. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserOut**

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
|**403** | Administrator privileges required for the user\&#39;s tenant. |  -  |
|**404** | No user exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersDeleteGroup**
> usersDeleteGroup(requestParameters: UserUsersDeleteGroupRequest)

Delete a user group.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let groupId: string; //Public id of the user group to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersDeleteGroup({
    groupId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersDeleteGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupId** | [**string**] | Public id of the user group to delete. | defaults to undefined|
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
|**400** | Group belongs to another tenant. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Administrator privileges required. |  -  |
|**404** | No user group exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersDeleteUser**
> usersDeleteUser(requestParameters: UserUsersDeleteUserRequest)

Schedule permanent deletion (irreversible): deactivate + flag the user and revoke their sessions synchronously, then reassign shared resources and hard-delete async.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let userId: string; //Public id of the user to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersDeleteUser({
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersDeleteUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**string**] | Public id of the user to delete. | defaults to undefined|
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
|**403** | Administrator privileges required for the user\&#39;s tenant. |  -  |
|**404** | No user exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersGetMyself**
> UserMeOut usersGetMyself(requestParameters: UserUsersGetMyselfRequest = {})

Return the profile of the currently authenticated user, including the effective feature-flag map for their tenant and the roles they hold.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersGetMyself({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersGetMyselfRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserMeOut**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersResetSsoIdentityRoute**
> ResetSsoIdentityOut usersResetSsoIdentityRoute(requestParameters: UserUsersResetSsoIdentityRouteRequest)

Forget the user\'s stored IdP identities and end their sessions. For a person whose directory account was recreated: their next SSO login links by email again, with the checks of a first link. A user without a stored identity is left as is.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let userId: string; //Public id of the user. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersResetSsoIdentityRoute({
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersResetSsoIdentityRouteRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userId** | [**string**] | Public id of the user. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ResetSsoIdentityOut**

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
|**403** | MANAGE_IDENTITY on the user\&#39;s tenant required. |  -  |
|**404** | No user with the given id. |  -  |
|**409** | The user is managed by a SCIM connection (&#x60;user_managed_by_scim&#x60;), is a platform operator (&#x60;user_is_operator&#x60;) or is being deleted (&#x60;user_deleting&#x60;). |  -  |
|**422** | The caller\&#39;s own account (&#x60;cannot_reset_own_identity&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersSyncExternalGroup**
> GroupSyncOut usersSyncExternalGroup(requestParameters: UserUsersSyncExternalGroupRequest)

Reconcile an external group\'s membership against its bound directory group.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let groupId: string; //Public id of the external group to sync. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersSyncExternalGroup({
    groupId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersSyncExternalGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupId** | [**string**] | Public id of the external group to sync. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**GroupSyncOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | The group does not belong to the caller\&#39;s tenant. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required, or the group\&#39;s directory has not granted the group read (&#x60;detail.error&#x60; is &#x60;entra_groups_consent_required&#x60;). |  -  |
|**404** | No group exists with the given id, or its directory group is gone (&#x60;detail.error&#x60; is &#x60;entra_group_not_found&#x60;). |  -  |
|**409** | The group is not an external (identity-provider) group. |  -  |
|**422** | The group\&#39;s Entra connection is not active, or it has none and the tenant has no Entra directory to read (&#x60;detail.error&#x60; is &#x60;entra_no_directory&#x60;). |  -  |
|**502** | The group\&#39;s directory could not be reached (&#x60;detail.error&#x60; is &#x60;entra_groups_unavailable&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersUpdateGroup**
> UserGroup usersUpdateGroup(requestParameters: UserUsersUpdateGroupRequest)

Update an existing user group.

### Example

```typescript
import {
    User,
    Configuration,
    GroupIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let groupId: string; //Public id of the user group to update. (default to undefined)
let groupIn: GroupIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersUpdateGroup({
    groupId,
    groupIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersUpdateGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupIn** | **GroupIn**|  | |
| **groupId** | [**string**] | Public id of the user group to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserGroup**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Group belongs to another tenant or caller lacks admin rights. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Administrator privileges required. |  -  |
|**404** | No user group exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersUpdateUser**
> UserOut usersUpdateUser(requestParameters: UserUsersUpdateUserRequest)

Update a user\'s profile, role, tenant, or email (not for SSO accounts); password changes are restricted.

### Example

```typescript
import {
    User,
    Configuration,
    UserUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let userId: string; //Public id of the user to update. (default to undefined)
let userUpdateIn: UserUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersUpdateUser({
    userId,
    userUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersUpdateUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userUpdateIn** | **UserUpdateIn**|  | |
| **userId** | [**string**] | Public id of the user to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UserOut**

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
|**403** | Insufficient privileges to change the requested fields or tenant, or the target tenant has no free seat. |  -  |
|**404** | No user exists with the given id. |  -  |
|**422** | Email change on an account that signs in with SSO. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **usersUpsertMembers**
> Array<UserGroupMember> usersUpsertMembers(requestParameters: UserUsersUpsertMembersRequest)

Synchronize group members — add new ones and remove missing ones.

### Example

```typescript
import {
    User,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new User(configuration);

let groupId: string; //Public id of the user group to update. (default to undefined)
let requestBody: Array<string | null>; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.usersUpsertMembers({
    groupId,
    requestBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UserUsersUpsertMembersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **requestBody** | **Array<string | null>**|  | |
| **groupId** | [**string**] | Public id of the user group to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<UserGroupMember>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Group belongs to another tenant. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Administrator privileges required. |  -  |
|**404** | No user group exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

