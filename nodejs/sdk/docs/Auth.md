# Auth

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**authExchangeToken**](#authexchangetoken) | **POST** /auth/exchange/token | Exchange for a service token|
|[**authGetEntraGroup**](#authgetentragroup) | **GET** /auth/entra/groups/{group_id} | Get an Entra directory group|
|[**authGetEntraGroups**](#authgetentragroups) | **GET** /auth/entra/groups | Get Entra group names|
|[**authLogin**](#authlogin) | **POST** /auth/token | Log in, or redeem a device grant|
|[**authSearchEntraGroups**](#authsearchentragroups) | **GET** /auth/entra/groups/search | Search Entra directory groups|
|[**authStartDeviceSignIn**](#authstartdevicesignin) | **POST** /auth/device | Start a device sign-in|

# **authExchangeToken**
> string authExchangeToken(requestParameters: AuthAuthExchangeTokenRequest)

Exchange the caller\'s token for a service token scoped to an AI application.

### Example

```typescript
import {
    Auth,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Auth(configuration);

let appId: string; //Public id of the AI application to scope the token to. (default to undefined)

const { status, data } = await apiInstance.authExchangeToken({
    appId
});
```

### Parameters

Pass these as properties of one request object (`AuthAuthExchangeTokenRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **appId** | [**string**] | Public id of the AI application to scope the token to. | defaults to undefined|


### Return type

**string**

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
|**404** | No application exists with the given public id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authGetEntraGroup**
> EntraGroupOut authGetEntraGroup(requestParameters: AuthAuthGetEntraGroupRequest)

Resolve the Entra directory group a HUB group is bound to, with its connection.

### Example

```typescript
import {
    Auth,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Auth(configuration);

let groupId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authGetEntraGroup({
    groupId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthAuthGetEntraGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**EntraGroupOut**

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
|**403** | Administrator privileges required, or no directory granted the group read: &#x60;detail.error&#x60; is &#x60;entra_groups_consent_required&#x60; and &#x60;detail.directories&#x60; lists each directory\&#39;s status. |  -  |
|**422** | No Entra directory to read: the tenant has no active Entra connection and the caller did not sign in with Entra (&#x60;detail.error&#x60; is &#x60;entra_no_directory&#x60;). |  -  |
|**502** | A directory that was needed could not be reached (&#x60;detail.error&#x60; is &#x60;entra_groups_unavailable&#x60;). |  -  |
|**404** | Every directory answered and none has the group (&#x60;detail.error&#x60; is &#x60;entra_group_not_found&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authGetEntraGroups**
> { [key: string]: ResponseAuthGetEntraGroupsValue; } authGetEntraGroups(requestParameters: AuthAuthGetEntraGroupsRequest = {})

Resolve Azure Entra group display names for the current user\'s groups.  Empty for a user who did not sign in with Entra.

### Example

```typescript
import {
    Auth,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Auth(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authGetEntraGroups({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthAuthGetEntraGroupsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: ResponseAuthGetEntraGroupsValue; }**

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

# **authLogin**
> DeviceTokenOut authLogin(requestParameters: AuthAuthLoginRequest = {})

The OAuth 2.0 token endpoint. The web app logs in with the password grant. A device client, such as the Office pane, redeems an approved device code here (RFC 8628) and renews its one-hour token with the refresh grant.

### Example

```typescript
import {
    Auth,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Auth(configuration);

let userAgent: string; // (optional) (default to undefined)
let xForwardedFor: string; // (optional) (default to undefined)
let sessionId: number; // (optional) (default to undefined)
let grantType: string; // (optional) (default to undefined)
let username: string; // (optional) (default to undefined)
let password: string; // (optional) (default to undefined)
let deviceCode: string; // (optional) (default to undefined)
let refreshToken: string; // (optional) (default to undefined)
let clientId: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authLogin({
    userAgent,
    xForwardedFor,
    sessionId,
    grantType,
    username,
    password,
    deviceCode,
    refreshToken,
    clientId
});
```

### Parameters

Pass these as properties of one request object (`AuthAuthLoginRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **userAgent** | [**string**] |  | (optional) defaults to undefined|
| **xForwardedFor** | [**string**] |  | (optional) defaults to undefined|
| **sessionId** | [**number**] |  | (optional) defaults to undefined|
| **grantType** | [**string**] |  | (optional) defaults to undefined|
| **username** | [**string**] |  | (optional) defaults to undefined|
| **password** | [**string**] |  | (optional) defaults to undefined|
| **deviceCode** | [**string**] |  | (optional) defaults to undefined|
| **refreshToken** | [**string**] |  | (optional) defaults to undefined|
| **clientId** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DeviceTokenOut**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | A device-code or refresh grant was refused, or the grant type is unknown. &#x60;detail.error&#x60; is the RFC 6749 or RFC 8628 code: &#x60;authorization_pending&#x60;, &#x60;slow_down&#x60;, &#x60;access_denied&#x60;, &#x60;expired_token&#x60;, &#x60;invalid_grant&#x60;, &#x60;invalid_client&#x60; or &#x60;unsupported_grant_type&#x60;. |  -  |
|**401** | Invalid email or password. |  -  |
|**422** | The password grant needs a username and a password. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authSearchEntraGroups**
> EntraGroupSearchOut authSearchEntraGroups(requestParameters: AuthAuthSearchEntraGroupsRequest = {})

Search/browse the groups of all of the tenant\'s Entra directories for binding to a HUB group.  Each active Entra connection is read with an app-only token (application permission Group.Read.All); the caller\'s own directory falls back to their sign-in. A directory that cannot be read is reported in `directories`.

### Example

```typescript
import {
    Auth,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Auth(configuration);

let q: string; //Name/description search; empty browses alphabetically (optional) (default to undefined)
let cursor: string; //Page cursor from a prior response\'s `next` (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authSearchEntraGroups({
    q,
    cursor,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthAuthSearchEntraGroupsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **q** | [**string**] | Name/description search; empty browses alphabetically | (optional) defaults to undefined|
| **cursor** | [**string**] | Page cursor from a prior response\&#39;s &#x60;next&#x60; | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**EntraGroupSearchOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Invalid page cursor. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Administrator privileges required, or no directory granted the group read: &#x60;detail.error&#x60; is &#x60;entra_groups_consent_required&#x60; and &#x60;detail.directories&#x60; lists each directory\&#39;s status. |  -  |
|**422** | No Entra directory to read: the tenant has no active Entra connection and the caller did not sign in with Entra (&#x60;detail.error&#x60; is &#x60;entra_no_directory&#x60;). |  -  |
|**502** | A directory that was needed could not be reached (&#x60;detail.error&#x60; is &#x60;entra_groups_unavailable&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authStartDeviceSignIn**
> DeviceAuthorizationOut authStartDeviceSignIn(requestParameters: AuthAuthStartDeviceSignInRequest)

RFC 8628 device authorization request. Needs no credential: the grant gives nothing until a signed-in person approves its user code.

### Example

```typescript
import {
    Auth,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Auth(configuration);

let clientId: string; //The device client, such as `excel`. (default to undefined)
let platform: string; // (optional) (default to undefined)
let installationId: string; // (optional) (default to undefined)
let clientVersion: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authStartDeviceSignIn({
    clientId,
    platform,
    installationId,
    clientVersion
});
```

### Parameters

Pass these as properties of one request object (`AuthAuthStartDeviceSignInRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **clientId** | [**string**] | The device client, such as &#x60;excel&#x60;. | defaults to undefined|
| **platform** | [**string**] |  | (optional) defaults to undefined|
| **installationId** | [**string**] |  | (optional) defaults to undefined|
| **clientVersion** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DeviceAuthorizationOut**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | The client may not sign in with a device code (&#x60;invalid_client&#x60;), or a field is malformed (&#x60;invalid_request&#x60;). |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

