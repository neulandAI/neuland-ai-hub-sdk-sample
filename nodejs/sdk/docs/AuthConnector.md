# AuthConnector

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**authGetCredentialTemplate**](#authgetcredentialtemplate) | **GET** /auth/connectors/{connector_id}/credential/template | Get connector credential template|
|[**authListConnectorStatus**](#authlistconnectorstatus) | **GET** /auth/connectors/status | List connector status|
|[**authRemoveAdminCredential**](#authremoveadmincredential) | **DELETE** /auth/connectors/{connector_id}/credential/admin | Remove the tenant-wide connector credential|
|[**authRevokeConsent**](#authrevokeconsent) | **DELETE** /auth/connectors/{connector_id}/consent | Revoke connector consent|
|[**authSetAdminCredential**](#authsetadmincredential) | **PUT** /auth/connectors/{connector_id}/credential/admin | Set the tenant-wide connector credential|
|[**authSetUserCredential**](#authsetusercredential) | **PUT** /auth/connectors/{connector_id}/credential/user | Set the caller\&#39;s connector credential|

# **authGetCredentialTemplate**
> CredentialTemplateOut authGetCredentialTemplate(requestParameters: AuthConnectorAuthGetCredentialTemplateRequest)

The admin and/or user parts this connector needs and whether each is set. Never returns stored secret values — only which fields are present.

### Example

```typescript
import {
    AuthConnector,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AuthConnector(configuration);

let connectorId: string; //Public id of the connector whose credential is being accessed. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authGetCredentialTemplate({
    connectorId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthConnectorAuthGetCredentialTemplateRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **connectorId** | [**string**] | Public id of the connector whose credential is being accessed. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**CredentialTemplateOut**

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
|**404** | No connector or credential template exists for the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authListConnectorStatus**
> Array<ConnectorStatusOut> authListConnectorStatus(requestParameters: AuthConnectorAuthListConnectorStatusRequest = {})

List the connectors the user may use with their per-user consent status.

### Example

```typescript
import {
    AuthConnector,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AuthConnector(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authListConnectorStatus({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthConnectorAuthListConnectorStatusRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ConnectorStatusOut>**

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

# **authRemoveAdminCredential**
> authRemoveAdminCredential(requestParameters: AuthConnectorAuthRemoveAdminCredentialRequest)

Remove the tenant-wide (admin) credential. Admin only.

### Example

```typescript
import {
    AuthConnector,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AuthConnector(configuration);

let connectorId: string; //Public id of the connector whose credential is being accessed. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authRemoveAdminCredential({
    connectorId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthConnectorAuthRemoveAdminCredentialRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **connectorId** | [**string**] | Public id of the connector whose credential is being accessed. | defaults to undefined|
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
|**403** | Administrator privileges required. |  -  |
|**404** | No connector/template exists, it has no admin credential fields, or none is set. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authRevokeConsent**
> authRevokeConsent(requestParameters: AuthConnectorAuthRevokeConsentRequest)

Disconnect a connector for the caller: revoke OAuth consent for OAuth connectors, or clear the caller\'s own credential for non-OAuth ones.

### Example

```typescript
import {
    AuthConnector,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AuthConnector(configuration);

let connectorId: string; //Public id of the connector to revoke consent for. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authRevokeConsent({
    connectorId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthConnectorAuthRevokeConsentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **connectorId** | [**string**] | Public id of the connector to revoke consent for. | defaults to undefined|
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
|**404** | No connector exists for the given id, or it has no per-user part to disconnect. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authSetAdminCredential**
> authSetAdminCredential(requestParameters: AuthConnectorAuthSetAdminCredentialRequest)

Store the tenant-wide (admin) credential fields. Admin only.

### Example

```typescript
import {
    AuthConnector,
    Configuration,
    CredentialIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AuthConnector(configuration);

let connectorId: string; //Public id of the connector whose credential is being accessed. (default to undefined)
let credentialIn: CredentialIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authSetAdminCredential({
    connectorId,
    credentialIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthConnectorAuthSetAdminCredentialRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **credentialIn** | **CredentialIn**|  | |
| **connectorId** | [**string**] | Public id of the connector whose credential is being accessed. | defaults to undefined|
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
|**403** | Administrator privileges required. |  -  |
|**404** | No connector/template exists, or it has no admin credential fields. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **authSetUserCredential**
> authSetUserCredential(requestParameters: AuthConnectorAuthSetUserCredentialRequest)

Store the caller\'s per-user credential fields.

### Example

```typescript
import {
    AuthConnector,
    Configuration,
    CredentialIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AuthConnector(configuration);

let connectorId: string; //Public id of the connector whose credential is being accessed. (default to undefined)
let credentialIn: CredentialIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.authSetUserCredential({
    connectorId,
    credentialIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AuthConnectorAuthSetUserCredentialRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **credentialIn** | **CredentialIn**|  | |
| **connectorId** | [**string**] | Public id of the connector whose credential is being accessed. | defaults to undefined|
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
|**404** | No connector/template exists, or it has no per-user credential fields. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

