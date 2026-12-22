# Role

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**rolesAssignRoleToGroup**](#rolesassignroletogroup) | **POST** /roles/{role_id}/groups/{group_id} | Assign a role to a group|
|[**rolesAssignRoleToUser**](#rolesassignroletouser) | **POST** /roles/{role_id}/users/{user_id} | Assign a role to a user|
|[**rolesCreateRole**](#rolescreaterole) | **POST** /roles/ | Create a custom role|
|[**rolesDeleteRole**](#rolesdeleterole) | **DELETE** /roles/{role_id} | Delete a role|
|[**rolesReassignRoleHolders**](#rolesreassignroleholders) | **POST** /roles/{role_id}/reassign | Move every holder of a role to another role|
|[**rolesSetDefaultRole**](#rolessetdefaultrole) | **PUT** /roles/{role_id}/default | Set a role as the tenant default|
|[**rolesUnassignRoleFromGroup**](#rolesunassignrolefromgroup) | **DELETE** /roles/{role_id}/groups/{group_id} | Unassign a role from a group|
|[**rolesUnassignRoleFromUser**](#rolesunassignrolefromuser) | **DELETE** /roles/{role_id}/users/{user_id} | Unassign a role from a user|
|[**rolesUpdateRole**](#rolesupdaterole) | **PATCH** /roles/{role_id} | Update a role|

# **rolesAssignRoleToGroup**
> rolesAssignRoleToGroup(requestParameters: RoleRolesAssignRoleToGroupRequest)

Assign a role to a group; members inherit it.

### Example

```typescript
import {
    Role,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to assign. (default to undefined)
let groupId: string; //Public id of the group to assign it to. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesAssignRoleToGroup({
    roleId,
    groupId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesAssignRoleToGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**string**] | Public id of the role to assign. | defaults to undefined|
| **groupId** | [**string**] | Public id of the group to assign it to. | defaults to undefined|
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
|**403** | MANAGE_GROUPS required, or the grant would exceed the caller\&#39;s own permissions. |  -  |
|**404** | No such role or group. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesAssignRoleToUser**
> rolesAssignRoleToUser(requestParameters: RoleRolesAssignRoleToUserRequest)

Assign a role to a user, bounded by the caller\'s own permissions and rank.

### Example

```typescript
import {
    Role,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to assign. (default to undefined)
let userId: string; //Public id of the user to assign it to. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesAssignRoleToUser({
    roleId,
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesAssignRoleToUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**string**] | Public id of the role to assign. | defaults to undefined|
| **userId** | [**string**] | Public id of the user to assign it to. | defaults to undefined|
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
|**403** | MANAGE_USERS required, or the grant would exceed the caller\&#39;s own permissions. |  -  |
|**404** | No such role or user. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesCreateRole**
> Role rolesCreateRole(requestParameters: RoleRolesCreateRoleRequest)

Create a tenant-scoped custom role and grant it the requested permissions.

### Example

```typescript
import {
    Role,
    Configuration,
    RoleIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleIn: RoleIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesCreateRole({
    roleIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesCreateRoleRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleIn** | **RoleIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Role**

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
|**403** | MANAGE_ROLES required, or permissions exceed the caller\&#39;s own. Setting a resource list additionally needs that kind\&#39;s MANAGE_*_ACCESS, and every item named must be one the caller holds. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesDeleteRole**
> rolesDeleteRole(requestParameters: RoleRolesDeleteRoleRequest)

Delete a custom role. Holders left with no role become roleless; system roles and the current default are protected.

### Example

```typescript
import {
    Role,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesDeleteRole({
    roleId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesDeleteRoleRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**string**] | Public id of the role to delete. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | MANAGE_ROLES required. |  -  |
|**404** | No role exists with the given id. |  -  |
|**422** | The Operator role and default roles cannot be deleted. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesReassignRoleHolders**
> RoleReassignOut rolesReassignRoleHolders(requestParameters: RoleRolesReassignRoleHoldersRequest)

Move every direct holder of a role to another role in one transaction.  Only the source role is revoked, so holders keep their other roles. The caller and the excluded users stay on the source role.

### Example

```typescript
import {
    Role,
    Configuration,
    RoleReassignIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to move the holders off. (default to undefined)
let roleReassignIn: RoleReassignIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesReassignRoleHolders({
    roleId,
    roleReassignIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesReassignRoleHoldersRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleReassignIn** | **RoleReassignIn**|  | |
| **roleId** | [**string**] | Public id of the role to move the holders off. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**RoleReassignOut**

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
|**403** | MANAGE_USERS required, or the grant would exceed the caller\&#39;s own permissions. |  -  |
|**404** | No such role or excluded user. |  -  |
|**422** | The roles are the same, belong to different tenants, or one is the Operator role. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesSetDefaultRole**
> rolesSetDefaultRole(requestParameters: RoleRolesSetDefaultRoleRequest)

Make a role the tenant\'s default: assigned to new users and used as the fallback when a user would be left with no role. Exactly one per tenant.

### Example

```typescript
import {
    Role,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to make default. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesSetDefaultRole({
    roleId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesSetDefaultRoleRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**string**] | Public id of the role to make default. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | MANAGE_ROLES required. |  -  |
|**404** | No role exists with the given id. |  -  |
|**422** | The Operator role cannot be a tenant default. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesUnassignRoleFromGroup**
> rolesUnassignRoleFromGroup(requestParameters: RoleRolesUnassignRoleFromGroupRequest)

Remove a role from a group.

### Example

```typescript
import {
    Role,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to remove. (default to undefined)
let groupId: string; //Public id of the group to remove it from. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesUnassignRoleFromGroup({
    roleId,
    groupId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesUnassignRoleFromGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**string**] | Public id of the role to remove. | defaults to undefined|
| **groupId** | [**string**] | Public id of the group to remove it from. | defaults to undefined|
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
|**403** | MANAGE_GROUPS required. |  -  |
|**404** | No such role or group. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesUnassignRoleFromUser**
> rolesUnassignRoleFromUser(requestParameters: RoleRolesUnassignRoleFromUserRequest)

Remove a role from a user.

### Example

```typescript
import {
    Role,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to remove. (default to undefined)
let userId: string; //Public id of the user to remove it from. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesUnassignRoleFromUser({
    roleId,
    userId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesUnassignRoleFromUserRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleId** | [**string**] | Public id of the role to remove. | defaults to undefined|
| **userId** | [**string**] | Public id of the user to remove it from. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | MANAGE_USERS required. |  -  |
|**404** | No such role or user. |  -  |
|**422** | Cannot remove the last platform super administrator. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rolesUpdateRole**
> Role rolesUpdateRole(requestParameters: RoleRolesUpdateRoleRequest)

Edit a role\'s name, permission set and/or the resources it grants.

### Example

```typescript
import {
    Role,
    Configuration,
    RoleUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Role(configuration);

let roleId: string; //Public id of the role to update. (default to undefined)
let roleUpdateIn: RoleUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.rolesUpdateRole({
    roleId,
    roleUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoleRolesUpdateRoleRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **roleUpdateIn** | **RoleUpdateIn**|  | |
| **roleId** | [**string**] | Public id of the role to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Role**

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
|**403** | MANAGE_ROLES required, or permissions exceed the caller\&#39;s own. Setting a resource list additionally needs that kind\&#39;s MANAGE_*_ACCESS, and every item named must be one the caller holds. |  -  |
|**404** | No role exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

