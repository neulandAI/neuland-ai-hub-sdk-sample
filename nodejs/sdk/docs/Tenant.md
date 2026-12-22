# Tenant

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**tenantsAddLibraryToTenants**](#tenantsaddlibrarytotenants) | **POST** /tenants/{tenant_id}/libraries/{library_id} | Assign a library to a tenant|
|[**tenantsCreateScimConnection**](#tenantscreatescimconnection) | **POST** /tenants/{tenant_id}/scim-connections | Add a SCIM connection to a tenant|
|[**tenantsCreateScimToken**](#tenantscreatescimtoken) | **POST** /tenants/{tenant_id}/scim-connections/{connection_id}/tokens | Issue a SCIM bearer token|
|[**tenantsCreateSsoConnection**](#tenantscreatessoconnection) | **POST** /tenants/{tenant_id}/sso-connections | Add an SSO connection to a tenant|
|[**tenantsCreateTenant**](#tenantscreatetenant) | **POST** /tenants/ | Create a tenant|
|[**tenantsCreateTenantConnector**](#tenantscreatetenantconnector) | **POST** /tenants/{tenant_id}/connectors/{connector_id} | Enable a connector for a tenant|
|[**tenantsCreateTenantModel**](#tenantscreatetenantmodel) | **POST** /tenants/{tenant_id}/models | Add a custom model|
|[**tenantsCreateTenantTool**](#tenantscreatetenanttool) | **POST** /tenants/{tenant_id}/tools/{tool_id} | Enable a tool for a tenant|
|[**tenantsDeleteScimConnection**](#tenantsdeletescimconnection) | **DELETE** /tenants/{tenant_id}/scim-connections/{connection_id} | Delete a SCIM connection|
|[**tenantsDeleteSsoConnection**](#tenantsdeletessoconnection) | **DELETE** /tenants/{tenant_id}/sso-connections/{connection_id} | Delete an SSO connection|
|[**tenantsDeleteTenant**](#tenantsdeletetenant) | **DELETE** /tenants/{tenant_id} | Delete a tenant|
|[**tenantsDeleteTenantConnector**](#tenantsdeletetenantconnector) | **DELETE** /tenants/{tenant_id}/connectors/{connector_id} | Disable a connector for a tenant|
|[**tenantsDeleteTenantModel**](#tenantsdeletetenantmodel) | **DELETE** /tenants/{tenant_id}/models/{model_id} | Disable a model for a tenant|
|[**tenantsDeleteTenantTool**](#tenantsdeletetenanttool) | **DELETE** /tenants/{tenant_id}/tools/{tool_id} | Disable a tool for a tenant|
|[**tenantsGetCurrentTenant**](#tenantsgetcurrenttenant) | **GET** /tenants/current | Get current tenant|
|[**tenantsGetScimConnection**](#tenantsgetscimconnection) | **GET** /tenants/{tenant_id}/scim-connections/{connection_id} | Get a SCIM connection|
|[**tenantsGetSsoConnection**](#tenantsgetssoconnection) | **GET** /tenants/{tenant_id}/sso-connections/{connection_id} | Get an SSO connection|
|[**tenantsGetTenantModelConfig**](#tenantsgettenantmodelconfig) | **GET** /tenants/{tenant_id}/models/{model_id}/config | Get a custom model\&#39;s configuration|
|[**tenantsListScimConnections**](#tenantslistscimconnections) | **GET** /tenants/{tenant_id}/scim-connections | List a tenant\&#39;s SCIM connections|
|[**tenantsListSsoConnections**](#tenantslistssoconnections) | **GET** /tenants/{tenant_id}/sso-connections | List a tenant\&#39;s SSO connections|
|[**tenantsListTenantModels**](#tenantslisttenantmodels) | **GET** /tenants/{tenant_id}/models | List the tenant\&#39;s models|
|[**tenantsPutTenantModel**](#tenantsputtenantmodel) | **PUT** /tenants/{tenant_id}/models/{model_id} | Enable a model for a tenant|
|[**tenantsRemoveTenantLibraryMember**](#tenantsremovetenantlibrarymember) | **DELETE** /tenants/{tenant_id}/libraries/{library_id} | Unassign a library from a tenant|
|[**tenantsRemoveTenantTarif**](#tenantsremovetenanttarif) | **DELETE** /tenants/{tenant_id}/tarif | Remove a tenant\&#39;s tariff|
|[**tenantsRevokeScimToken**](#tenantsrevokescimtoken) | **DELETE** /tenants/{tenant_id}/scim-connections/{connection_id}/tokens/{token_id} | Revoke a SCIM bearer token|
|[**tenantsStartSsoConnectionTest**](#tenantsstartssoconnectiontest) | **POST** /tenants/{tenant_id}/sso-connections/{connection_id}/test | Start a test login through an SSO connection|
|[**tenantsTestTenantModel**](#tenantstesttenantmodel) | **POST** /tenants/{tenant_id}/models/test | Test a custom model\&#39;s connection|
|[**tenantsUpdateCurrentTenant**](#tenantsupdatecurrenttenant) | **PATCH** /tenants/current | Update current tenant|
|[**tenantsUpdateScimConnection**](#tenantsupdatescimconnection) | **PATCH** /tenants/{tenant_id}/scim-connections/{connection_id} | Update a SCIM connection|
|[**tenantsUpdateSsoConnection**](#tenantsupdatessoconnection) | **PATCH** /tenants/{tenant_id}/sso-connections/{connection_id} | Update an SSO connection|
|[**tenantsUpdateTenant**](#tenantsupdatetenant) | **PATCH** /tenants/{tenant_id} | Update a tenant|
|[**tenantsUpdateTenantModel**](#tenantsupdatetenantmodel) | **PATCH** /tenants/{tenant_id}/models/{model_id} | Edit a custom model|
|[**tenantsVerifyCurrentTenantDomain**](#tenantsverifycurrenttenantdomain) | **POST** /tenants/current/domains/{domain}/verify | Verify a domain of the current tenant via DNS|

# **tenantsAddLibraryToTenants**
> any tenantsAddLibraryToTenants(requestParameters: TenantTenantsAddLibraryToTenantsRequest)

Assign a library to a tenant (library owner who is admin of that tenant).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let libraryId: string; //Public id of the library to assign. (default to undefined)
let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsAddLibraryToTenants({
    libraryId,
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsAddLibraryToTenantsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryId** | [**string**] | Public id of the library to assign. | defaults to undefined|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Library owner and tenant admin privileges required. |  -  |
|**404** | Current user not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateScimConnection**
> ScimConnectionOut tenantsCreateScimConnection(requestParameters: TenantTenantsCreateScimConnectionRequest)

Created disabled unless `enabled`; issue a token, enter it with `scim_base_url` at the IdP, then enable.

### Example

```typescript
import {
    Tenant,
    Configuration,
    ScimConnectionIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let scimConnectionIn: ScimConnectionIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateScimConnection({
    tenantId,
    scimConnectionIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateScimConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **scimConnectionIn** | **ScimConnectionIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ScimConnectionOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**409** | The name is taken, or two tokens are already live. |  -  |
|**422** | The SSO connection is not the tenant\&#39;s. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateScimToken**
> ScimTokenCreatedOut tenantsCreateScimToken(requestParameters: TenantTenantsCreateScimTokenRequest)

The token is in this response only; at most two are live at a time.

### Example

```typescript
import {
    Tenant,
    Configuration,
    ScimTokenIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the SCIM connection. (default to undefined)
let scimTokenIn: ScimTokenIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateScimToken({
    tenantId,
    connectionId,
    scimTokenIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateScimTokenRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **scimTokenIn** | **ScimTokenIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the SCIM connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ScimTokenCreatedOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**409** | The name is taken, or two tokens are already live. |  -  |
|**422** | The SSO connection is not the tenant\&#39;s. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateSsoConnection**
> SsoConnectionOut tenantsCreateSsoConnection(requestParameters: TenantTenantsCreateSsoConnectionRequest)

Add an identity provider; `domains` routes those email domains\' logins to it. A tenant admin\'s connection starts as a draft: activate it after a test login (`POST .../test`).

### Example

```typescript
import {
    Tenant,
    Configuration,
    SsoConnectionIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let ssoConnectionIn: SsoConnectionIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateSsoConnection({
    tenantId,
    ssoConnectionIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateSsoConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **ssoConnectionIn** | **SsoConnectionIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SsoConnectionOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No tenant or SSO connection exists with the given id. |  -  |
|**409** | The issuer is taken, a domain is linked to another connection (&#x60;sso_domain_taken&#x60;), or a draft is activated without a test login (&#x60;sso_connection_untested&#x60;). |  -  |
|**422** | Invalid issuer (https only) or provider, an own client without a secret, a domain that is not the tenant\&#39;s, or an unverified domain linked by a tenant admin (&#x60;sso_domain_unverified&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateTenant**
> TenantOut tenantsCreateTenant(requestParameters: TenantTenantsCreateTenantRequest)

Create a new tenant (platform operator or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration,
    TenantIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantIn: TenantIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateTenant({
    tenantIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateTenantRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantIn** | **TenantIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TenantOut**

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
|**403** | Tenant admin privileges required, or not permitted to create this kind of tenant. |  -  |
|**404** | Current user or parent tenant not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateTenantConnector**
> any tenantsCreateTenantConnector(requestParameters: TenantTenantsCreateTenantConnectorRequest)

Enable a connector for a tenant (superadmin or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectorId: string; //Public id of the connector to enable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateTenantConnector({
    tenantId,
    connectorId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateTenantConnectorRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectorId** | [**string**] | Public id of the connector to enable. | defaults to undefined|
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
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Superadmin or parent tenant admin required. |  -  |
|**404** | No connector exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateTenantModel**
> CustomModelConfigOut tenantsCreateTenantModel(requestParameters: TenantTenantsCreateTenantModelRequest)

Add a model only this tenant can see and use, and enable it by default.

### Example

```typescript
import {
    Tenant,
    Configuration,
    CustomModelIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let customModelIn: CustomModelIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateTenantModel({
    tenantId,
    customModelIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateTenantModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **customModelIn** | **CustomModelIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**CustomModelConfigOut**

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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant not found. |  -  |
|**409** | The name is already taken. |  -  |
|**422** | The configuration is incomplete for its hosting. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsCreateTenantTool**
> any tenantsCreateTenantTool(requestParameters: TenantTenantsCreateTenantToolRequest)

Enable a tool for a tenant (superadmin or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let toolId: string; //Public id of the tool to enable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsCreateTenantTool({
    tenantId,
    toolId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsCreateTenantToolRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **toolId** | [**string**] | Public id of the tool to enable. | defaults to undefined|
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
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Superadmin or parent tenant admin required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsDeleteScimConnection**
> tenantsDeleteScimConnection(requestParameters: TenantTenantsDeleteScimConnectionRequest)

Its tokens stop working; its users and groups stay, managed in the Hub.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the SCIM connection. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeleteScimConnection({
    tenantId,
    connectionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsDeleteScimConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the SCIM connection. | defaults to undefined|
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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsDeleteSsoConnection**
> SsoConnectionDeletedOut tenantsDeleteSsoConnection(requestParameters: TenantTenantsDeleteSsoConnectionRequest)

Remove an identity provider: end the sessions signed in through it and deactivate the users who could sign in only through it (their data stays). Disabling it instead pauses it and keeps the users active.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the connection. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeleteSsoConnection({
    tenantId,
    connectionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsDeleteSsoConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SsoConnectionDeletedOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No tenant or SSO connection exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsDeleteTenant**
> tenantsDeleteTenant(requestParameters: TenantTenantsDeleteTenantRequest)

Delete a tenant by id (superadmin or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeleteTenant({
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsDeleteTenantRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant to delete. | defaults to undefined|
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
|**403** | Superadmin or parent tenant admin required. |  -  |
|**404** | No tenant exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsDeleteTenantConnector**
> tenantsDeleteTenantConnector(requestParameters: TenantTenantsDeleteTenantConnectorRequest)

Disable a connector for a tenant (superadmin or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectorId: string; //Public id of the connector to disable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeleteTenantConnector({
    tenantId,
    connectorId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsDeleteTenantConnectorRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectorId** | [**string**] | Public id of the connector to disable. | defaults to undefined|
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
|**403** | Superadmin or parent tenant admin required. |  -  |
|**404** | The connector is not enabled for the tenant. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsDeleteTenantModel**
> tenantsDeleteTenantModel(requestParameters: TenantTenantsDeleteTenantModelRequest)

Disable an LLM catalog model for a tenant.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let modelId: string; //Public id of the LLM catalog model to disable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeleteTenantModel({
    tenantId,
    modelId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsDeleteTenantModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **modelId** | [**string**] | Public id of the LLM catalog model to disable. | defaults to undefined|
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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant model association not found. |  -  |
|**409** | Would leave the tenant with no usable chat model. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsDeleteTenantTool**
> tenantsDeleteTenantTool(requestParameters: TenantTenantsDeleteTenantToolRequest)

Disable a tool for a tenant (superadmin or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let toolId: string; //Public id of the tool to disable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsDeleteTenantTool({
    tenantId,
    toolId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsDeleteTenantToolRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **toolId** | [**string**] | Public id of the tool to disable. | defaults to undefined|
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
|**403** | Superadmin or parent tenant admin required. |  -  |
|**404** | The tool is not enabled for the tenant. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsGetCurrentTenant**
> TenantOut tenantsGetCurrentTenant(requestParameters: TenantTenantsGetCurrentTenantRequest = {})

Get the tenant the current user belongs to.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsGetCurrentTenant({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsGetCurrentTenantRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TenantOut**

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

# **tenantsGetScimConnection**
> ScimConnectionOut tenantsGetScimConnection(requestParameters: TenantTenantsGetScimConnectionRequest)

One SCIM connection with its tokens (never their values).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the SCIM connection. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsGetScimConnection({
    tenantId,
    connectionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsGetScimConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the SCIM connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ScimConnectionOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsGetSsoConnection**
> SsoConnectionOut tenantsGetSsoConnection(requestParameters: TenantTenantsGetSsoConnectionRequest)

One of the tenant\'s identity providers, with its last login and error.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the connection. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsGetSsoConnection({
    tenantId,
    connectionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsGetSsoConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SsoConnectionOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No tenant or SSO connection exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsGetTenantModelConfig**
> CustomModelConfigOut tenantsGetTenantModelConfig(requestParameters: TenantTenantsGetTenantModelConfigRequest)

The saved configuration of one of the tenant\'s own models, to edit it. Keys are never returned; `has_api_key` says whether one is stored.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let modelId: string; //Public id of one of the tenant\'s models. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsGetTenantModelConfig({
    tenantId,
    modelId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsGetTenantModelConfigRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **modelId** | [**string**] | Public id of one of the tenant\&#39;s models. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**CustomModelConfigOut**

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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant or model not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsListScimConnections**
> Array<ScimConnectionOut> tenantsListScimConnections(requestParameters: TenantTenantsListScimConnectionsRequest)

The identity providers that provision the tenant\'s users over SCIM.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsListScimConnections({
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsListScimConnectionsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ScimConnectionOut>**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsListSsoConnections**
> Array<SsoConnectionOut> tenantsListSsoConnections(requestParameters: TenantTenantsListSsoConnectionsRequest)

The identity providers the tenant\'s users sign in with.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsListSsoConnections({
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsListSsoConnectionsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<SsoConnectionOut>**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No tenant or SSO connection exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsListTenantModels**
> Array<TenantModelOut> tenantsListTenantModels(requestParameters: TenantTenantsListTenantModelsRequest)

Every model the tenant can turn on, with its enabled / default state.  In-service platform models plus the models the tenant added itself, each with its maker, hosting location code, data residency (EU / US / GLOBAL, from the GDPR flag and the code) and prices per token.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsListTenantModels({
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsListTenantModelsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<TenantModelOut>**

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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant not found. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsPutTenantModel**
> TenantLLM tenantsPutTenantModel(requestParameters: TenantTenantsPutTenantModelRequest)

Enable an LLM catalog model for a tenant.

### Example

```typescript
import {
    Tenant,
    Configuration,
    TenantModelIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let modelId: string; //Public id of the LLM catalog model to enable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let tenantModelIn: TenantModelIn; // (optional)

const { status, data } = await apiInstance.tenantsPutTenantModel({
    tenantId,
    modelId,
    cookieName,
    tenantModelIn
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsPutTenantModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantModelIn** | **TenantModelIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **modelId** | [**string**] | Public id of the LLM catalog model to enable. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TenantLLM**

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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant or catalog model not found. |  -  |
|**409** | Model is out of service, or the tenant has its own model with the same name. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsRemoveTenantLibraryMember**
> tenantsRemoveTenantLibraryMember(requestParameters: TenantTenantsRemoveTenantLibraryMemberRequest)

Remove a library assignment from a tenant (library owner who is tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let libraryId: string; //Public id of the library to unassign. (default to undefined)
let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsRemoveTenantLibraryMember({
    libraryId,
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsRemoveTenantLibraryMemberRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **libraryId** | [**string**] | Public id of the library to unassign. | defaults to undefined|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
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
|**403** | Library owner and tenant admin privileges required. |  -  |
|**404** | The library is not assigned to the tenant. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsRemoveTenantTarif**
> tenantsRemoveTenantTarif(requestParameters: TenantTenantsRemoveTenantTarifRequest)

End the tenant\'s active tariff. The tenant is then on no plan, which the budget gate does not limit.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsRemoveTenantTarif({
    tenantId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsRemoveTenantTarifRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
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
|**403** | Superadmin or parent tenant admin required; a parent tenant admin may only remove a tariff created within their tenant. |  -  |
|**404** | No tenant exists with the given id, or it has no active tariff. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsRevokeScimToken**
> tenantsRevokeScimToken(requestParameters: TenantTenantsRevokeScimTokenRequest)

The IdP gets 401 with this token from now on.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the SCIM connection. (default to undefined)
let tokenId: string; //Public id of the token. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsRevokeScimToken({
    tenantId,
    connectionId,
    tokenId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsRevokeScimTokenRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the SCIM connection. | defaults to undefined|
| **tokenId** | [**string**] | Public id of the token. | defaults to undefined|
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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsStartSsoConnectionTest**
> SsoInitOut tenantsStartSsoConnectionTest(requestParameters: TenantTenantsStartSsoConnectionTestRequest)

The IdP authorize URL of a test login, in any status. Its exchange (`POST /auth/sso/{slug}/{provider}/exchange`) checks the OAuth client and the directory and returns `{\"test_succeeded\": true}`, records it on the connection and signs nobody in.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the connection. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsStartSsoConnectionTest({
    tenantId,
    connectionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsStartSsoConnectionTestRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SsoInitOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No tenant or SSO connection exists with the given id. |  -  |
|**503** | The connection\&#39;s OAuth client or the redirect URI is not configured. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsTestTenantModel**
> LLMConnectionTestOut tenantsTestTenantModel(requestParameters: TenantTenantsTestTenantModelRequest)

Send one short request with an unsaved configuration.  With `model_id`, the saved model supplies whatever the payload omits, the stored key included. A reachable-but-failing configuration returns `ok=false` with HTTP 200 and the provider\'s message in `detail`.

### Example

```typescript
import {
    Tenant,
    Configuration,
    CustomModelTestIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let customModelTestIn: CustomModelTestIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsTestTenantModel({
    tenantId,
    customModelTestIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsTestTenantModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **customModelTestIn** | **CustomModelTestIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**LLMConnectionTestOut**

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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant or model not found. |  -  |
|**422** | The configuration is incomplete for its hosting. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsUpdateCurrentTenant**
> TenantOut tenantsUpdateCurrentTenant(requestParameters: TenantTenantsUpdateCurrentTenantRequest)

Update the current user\'s tenant (tenant admin; some fields superadmin-only).

### Example

```typescript
import {
    Tenant,
    Configuration,
    TenantUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantUpdateIn: TenantUpdateIn; //
let force: boolean; //Allow `domains` or `domain` to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsUpdateCurrentTenant({
    tenantUpdateIn,
    force,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsUpdateCurrentTenantRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantUpdateIn** | **TenantUpdateIn**|  | |
| **force** | [**boolean**] | Allow &#x60;domains&#x60; or &#x60;domain&#x60; to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. | (optional) defaults to false|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TenantOut**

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
|**403** | Tenant admin privileges required, or superadmin required to change protected fields. |  -  |
|**409** | &#x60;verified_domain_removal&#x60;: &#x60;domains&#x60; or &#x60;domain&#x60; would remove a verified domain; repeat with &#x60;force&#x3D;true&#x60; to remove it. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsUpdateScimConnection**
> ScimConnectionOut tenantsUpdateScimConnection(requestParameters: TenantTenantsUpdateScimConnectionRequest)

Rename, enable or disable (its tokens then get 401), or link another SSO connection.

### Example

```typescript
import {
    Tenant,
    Configuration,
    ScimConnectionUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the SCIM connection. (default to undefined)
let scimConnectionUpdateIn: ScimConnectionUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsUpdateScimConnection({
    tenantId,
    connectionId,
    scimConnectionUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsUpdateScimConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **scimConnectionUpdateIn** | **ScimConnectionUpdateIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the SCIM connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ScimConnectionOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No such tenant or SCIM connection. |  -  |
|**409** | The name is taken, or two tokens are already live. |  -  |
|**422** | The SSO connection is not the tenant\&#39;s. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsUpdateSsoConnection**
> SsoConnectionOut tenantsUpdateSsoConnection(requestParameters: TenantTenantsUpdateSsoConnectionRequest)

Rename, activate or disable (ending its sessions: see `sessions_ended`), change the own client, the JIT rule or the linked domains. The issuer cannot change. A new OAuth client needs a new test login before a draft activates.

### Example

```typescript
import {
    Tenant,
    Configuration,
    SsoConnectionUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let connectionId: string; //Public id of the connection. (default to undefined)
let ssoConnectionUpdateIn: SsoConnectionUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsUpdateSsoConnection({
    tenantId,
    connectionId,
    ssoConnectionUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsUpdateSsoConnectionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **ssoConnectionUpdateIn** | **SsoConnectionUpdateIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **connectionId** | [**string**] | Public id of the connection. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SsoConnectionOut**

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
|**403** | MANAGE_IDENTITY required. |  -  |
|**404** | No tenant or SSO connection exists with the given id. |  -  |
|**409** | The issuer is taken, a domain is linked to another connection (&#x60;sso_domain_taken&#x60;), or a draft is activated without a test login (&#x60;sso_connection_untested&#x60;). |  -  |
|**422** | Invalid issuer (https only) or provider, an own client without a secret, a domain that is not the tenant\&#39;s, or an unverified domain linked by a tenant admin (&#x60;sso_domain_unverified&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsUpdateTenant**
> TenantOut tenantsUpdateTenant(requestParameters: TenantTenantsUpdateTenantRequest)

Update a tenant by id (superadmin or parent tenant admin).

### Example

```typescript
import {
    Tenant,
    Configuration,
    TenantUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant to update. (default to undefined)
let tenantUpdateIn: TenantUpdateIn; //
let force: boolean; //Allow `domains` or `domain` to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsUpdateTenant({
    tenantId,
    tenantUpdateIn,
    force,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsUpdateTenantRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tenantUpdateIn** | **TenantUpdateIn**|  | |
| **tenantId** | [**string**] | Public id of the tenant to update. | defaults to undefined|
| **force** | [**boolean**] | Allow &#x60;domains&#x60; or &#x60;domain&#x60; to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. | (optional) defaults to false|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TenantOut**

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
|**403** | Superadmin or parent tenant admin required; some fields require superadmin. |  -  |
|**404** | No tenant exists with the given id. |  -  |
|**409** | &#x60;verified_domain_removal&#x60;: &#x60;domains&#x60; or &#x60;domain&#x60; would remove a verified domain; repeat with &#x60;force&#x3D;true&#x60; to remove it. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsUpdateTenantModel**
> CustomModelConfigOut tenantsUpdateTenantModel(requestParameters: TenantTenantsUpdateTenantModelRequest)

Change one of the tenant\'s own models; platform models are read-only.  Omitted fields keep their value, an omitted key keeps the stored one. Changing `hosting` drops the stored key, so send the new one with it.

### Example

```typescript
import {
    Tenant,
    Configuration,
    CustomModelUpdate
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let tenantId: string; //Public id of the tenant. (default to undefined)
let modelId: string; //Public id of one of the tenant\'s models. (default to undefined)
let customModelUpdate: CustomModelUpdate; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsUpdateTenantModel({
    tenantId,
    modelId,
    customModelUpdate,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsUpdateTenantModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **customModelUpdate** | **CustomModelUpdate**|  | |
| **tenantId** | [**string**] | Public id of the tenant. | defaults to undefined|
| **modelId** | [**string**] | Public id of one of the tenant\&#39;s models. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**CustomModelConfigOut**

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
|**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
|**404** | Tenant or model not found. |  -  |
|**409** | The name is already taken. |  -  |
|**422** | The configuration is incomplete for its hosting. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenantsVerifyCurrentTenantDomain**
> TenantDomainOut tenantsVerifyCurrentTenantDomain(requestParameters: TenantTenantsVerifyCurrentTenantDomainRequest)

Look up the TXT record at `_neuland-verification.<domain>`. On a verified or lapsed domain this checks again; a match clears the lapse.

### Example

```typescript
import {
    Tenant,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tenant(configuration);

let domain: string; //Email domain to verify. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tenantsVerifyCurrentTenantDomain({
    domain,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TenantTenantsVerifyCurrentTenantDomainRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **domain** | [**string**] | Email domain to verify. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TenantDomainOut**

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
|**404** | &#x60;domain_not_claimed&#x60;: the tenant has not claimed the domain. |  -  |
|**422** | &#x60;txt_not_found&#x60;: the TXT record was not found; &#x60;invalid_domain&#x60;: not a valid domain. |  -  |
|**429** | &#x60;verify_rate_limited&#x60;: the domain was checked moments ago; retry after &#x60;Retry-After&#x60; seconds. |  -  |
|**503** | &#x60;dns_unavailable&#x60;: the DNS record could not be checked; try again. |  -  |
|**403** | Tenant admin privileges required. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

