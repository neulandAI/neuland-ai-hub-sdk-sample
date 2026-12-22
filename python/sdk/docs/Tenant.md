# neuland_hub_sdk.Tenant

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**tenants_add_library_to_tenants**](Tenant.md#tenants_add_library_to_tenants) | **POST** /tenants/{tenant_id}/libraries/{library_id} | Assign a library to a tenant
[**tenants_create_scim_connection**](Tenant.md#tenants_create_scim_connection) | **POST** /tenants/{tenant_id}/scim-connections | Add a SCIM connection to a tenant
[**tenants_create_scim_token**](Tenant.md#tenants_create_scim_token) | **POST** /tenants/{tenant_id}/scim-connections/{connection_id}/tokens | Issue a SCIM bearer token
[**tenants_create_sso_connection**](Tenant.md#tenants_create_sso_connection) | **POST** /tenants/{tenant_id}/sso-connections | Add an SSO connection to a tenant
[**tenants_create_tenant**](Tenant.md#tenants_create_tenant) | **POST** /tenants/ | Create a tenant
[**tenants_create_tenant_connector**](Tenant.md#tenants_create_tenant_connector) | **POST** /tenants/{tenant_id}/connectors/{connector_id} | Enable a connector for a tenant
[**tenants_create_tenant_model**](Tenant.md#tenants_create_tenant_model) | **POST** /tenants/{tenant_id}/models | Add a custom model
[**tenants_create_tenant_tool**](Tenant.md#tenants_create_tenant_tool) | **POST** /tenants/{tenant_id}/tools/{tool_id} | Enable a tool for a tenant
[**tenants_delete_scim_connection**](Tenant.md#tenants_delete_scim_connection) | **DELETE** /tenants/{tenant_id}/scim-connections/{connection_id} | Delete a SCIM connection
[**tenants_delete_sso_connection**](Tenant.md#tenants_delete_sso_connection) | **DELETE** /tenants/{tenant_id}/sso-connections/{connection_id} | Delete an SSO connection
[**tenants_delete_tenant**](Tenant.md#tenants_delete_tenant) | **DELETE** /tenants/{tenant_id} | Delete a tenant
[**tenants_delete_tenant_connector**](Tenant.md#tenants_delete_tenant_connector) | **DELETE** /tenants/{tenant_id}/connectors/{connector_id} | Disable a connector for a tenant
[**tenants_delete_tenant_model**](Tenant.md#tenants_delete_tenant_model) | **DELETE** /tenants/{tenant_id}/models/{model_id} | Disable a model for a tenant
[**tenants_delete_tenant_tool**](Tenant.md#tenants_delete_tenant_tool) | **DELETE** /tenants/{tenant_id}/tools/{tool_id} | Disable a tool for a tenant
[**tenants_get_current_tenant**](Tenant.md#tenants_get_current_tenant) | **GET** /tenants/current | Get current tenant
[**tenants_get_scim_connection**](Tenant.md#tenants_get_scim_connection) | **GET** /tenants/{tenant_id}/scim-connections/{connection_id} | Get a SCIM connection
[**tenants_get_sso_connection**](Tenant.md#tenants_get_sso_connection) | **GET** /tenants/{tenant_id}/sso-connections/{connection_id} | Get an SSO connection
[**tenants_get_tenant_model_config**](Tenant.md#tenants_get_tenant_model_config) | **GET** /tenants/{tenant_id}/models/{model_id}/config | Get a custom model&#39;s configuration
[**tenants_list_scim_connections**](Tenant.md#tenants_list_scim_connections) | **GET** /tenants/{tenant_id}/scim-connections | List a tenant&#39;s SCIM connections
[**tenants_list_sso_connections**](Tenant.md#tenants_list_sso_connections) | **GET** /tenants/{tenant_id}/sso-connections | List a tenant&#39;s SSO connections
[**tenants_list_tenant_models**](Tenant.md#tenants_list_tenant_models) | **GET** /tenants/{tenant_id}/models | List the tenant&#39;s models
[**tenants_put_tenant_model**](Tenant.md#tenants_put_tenant_model) | **PUT** /tenants/{tenant_id}/models/{model_id} | Enable a model for a tenant
[**tenants_remove_tenant_library_member**](Tenant.md#tenants_remove_tenant_library_member) | **DELETE** /tenants/{tenant_id}/libraries/{library_id} | Unassign a library from a tenant
[**tenants_remove_tenant_tarif**](Tenant.md#tenants_remove_tenant_tarif) | **DELETE** /tenants/{tenant_id}/tarif | Remove a tenant&#39;s tariff
[**tenants_revoke_scim_token**](Tenant.md#tenants_revoke_scim_token) | **DELETE** /tenants/{tenant_id}/scim-connections/{connection_id}/tokens/{token_id} | Revoke a SCIM bearer token
[**tenants_start_sso_connection_test**](Tenant.md#tenants_start_sso_connection_test) | **POST** /tenants/{tenant_id}/sso-connections/{connection_id}/test | Start a test login through an SSO connection
[**tenants_test_tenant_model**](Tenant.md#tenants_test_tenant_model) | **POST** /tenants/{tenant_id}/models/test | Test a custom model&#39;s connection
[**tenants_update_current_tenant**](Tenant.md#tenants_update_current_tenant) | **PATCH** /tenants/current | Update current tenant
[**tenants_update_scim_connection**](Tenant.md#tenants_update_scim_connection) | **PATCH** /tenants/{tenant_id}/scim-connections/{connection_id} | Update a SCIM connection
[**tenants_update_sso_connection**](Tenant.md#tenants_update_sso_connection) | **PATCH** /tenants/{tenant_id}/sso-connections/{connection_id} | Update an SSO connection
[**tenants_update_tenant**](Tenant.md#tenants_update_tenant) | **PATCH** /tenants/{tenant_id} | Update a tenant
[**tenants_update_tenant_model**](Tenant.md#tenants_update_tenant_model) | **PATCH** /tenants/{tenant_id}/models/{model_id} | Edit a custom model
[**tenants_verify_current_tenant_domain**](Tenant.md#tenants_verify_current_tenant_domain) | **POST** /tenants/current/domains/{domain}/verify | Verify a domain of the current tenant via DNS


# **tenants_add_library_to_tenants**
> object tenants_add_library_to_tenants(library_id, tenant_id, cookie_name=cookie_name)

Assign a library to a tenant

Assign a library to a tenant (library owner who is admin of that tenant).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the library to assign.
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Assign a library to a tenant
        api_response = api_instance.tenants_add_library_to_tenants(library_id, tenant_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_add_library_to_tenants:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_add_library_to_tenants: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **library_id** | **UUID**| Public id of the library to assign. | 
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Library owner and tenant admin privileges required. |  -  |
**404** | Current user not found. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_scim_connection**
> ScimConnectionOut tenants_create_scim_connection(tenant_id, scim_connection_in, cookie_name=cookie_name)

Add a SCIM connection to a tenant

Created disabled unless `enabled`; issue a token, enter it with
`scim_base_url` at the IdP, then enable.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.scim_connection_in import ScimConnectionIn
from neuland_hub_sdk.models.scim_connection_out import ScimConnectionOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    scim_connection_in = neuland_hub_sdk.ScimConnectionIn() # ScimConnectionIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Add a SCIM connection to a tenant
        api_response = api_instance.tenants_create_scim_connection(tenant_id, scim_connection_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_scim_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_scim_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **scim_connection_in** | [**ScimConnectionIn**](ScimConnectionIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ScimConnectionOut**](ScimConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**409** | The name is taken, or two tokens are already live. |  -  |
**422** | The SSO connection is not the tenant&#39;s. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_scim_token**
> ScimTokenCreatedOut tenants_create_scim_token(tenant_id, connection_id, scim_token_in, cookie_name=cookie_name)

Issue a SCIM bearer token

The token is in this response only; at most two are live at a time.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.scim_token_created_out import ScimTokenCreatedOut
from neuland_hub_sdk.models.scim_token_in import ScimTokenIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the SCIM connection.
    scim_token_in = neuland_hub_sdk.ScimTokenIn() # ScimTokenIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Issue a SCIM bearer token
        api_response = api_instance.tenants_create_scim_token(tenant_id, connection_id, scim_token_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_scim_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_scim_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the SCIM connection. | 
 **scim_token_in** | [**ScimTokenIn**](ScimTokenIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ScimTokenCreatedOut**](ScimTokenCreatedOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**409** | The name is taken, or two tokens are already live. |  -  |
**422** | The SSO connection is not the tenant&#39;s. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_sso_connection**
> SsoConnectionOut tenants_create_sso_connection(tenant_id, sso_connection_in, cookie_name=cookie_name)

Add an SSO connection to a tenant

Add an identity provider; `domains` routes those email domains' logins to
it. A tenant admin's connection starts as a draft: activate it after a test
login (`POST .../test`).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.sso_connection_in import SsoConnectionIn
from neuland_hub_sdk.models.sso_connection_out import SsoConnectionOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    sso_connection_in = neuland_hub_sdk.SsoConnectionIn() # SsoConnectionIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Add an SSO connection to a tenant
        api_response = api_instance.tenants_create_sso_connection(tenant_id, sso_connection_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_sso_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_sso_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **sso_connection_in** | [**SsoConnectionIn**](SsoConnectionIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**SsoConnectionOut**](SsoConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No tenant or SSO connection exists with the given id. |  -  |
**409** | The issuer is taken, a domain is linked to another connection (&#x60;sso_domain_taken&#x60;), or a draft is activated without a test login (&#x60;sso_connection_untested&#x60;). |  -  |
**422** | Invalid issuer (https only) or provider, an own client without a secret, a domain that is not the tenant&#39;s, or an unverified domain linked by a tenant admin (&#x60;sso_domain_unverified&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_tenant**
> TenantOut tenants_create_tenant(tenant_in, cookie_name=cookie_name)

Create a tenant

Create a new tenant (platform operator or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_in import TenantIn
from neuland_hub_sdk.models.tenant_out import TenantOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_in = neuland_hub_sdk.TenantIn() # TenantIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Create a tenant
        api_response = api_instance.tenants_create_tenant(tenant_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_tenant:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_tenant: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_in** | [**TenantIn**](TenantIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TenantOut**](TenantOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Tenant admin privileges required, or not permitted to create this kind of tenant. |  -  |
**404** | Current user or parent tenant not found. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_tenant_connector**
> object tenants_create_tenant_connector(tenant_id, connector_id, cookie_name=cookie_name)

Enable a connector for a tenant

Enable a connector for a tenant (superadmin or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connector_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the connector to enable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Enable a connector for a tenant
        api_response = api_instance.tenants_create_tenant_connector(tenant_id, connector_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_tenant_connector:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_tenant_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connector_id** | **UUID**| Public id of the connector to enable. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required. |  -  |
**404** | No connector exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_tenant_model**
> CustomModelConfigOut tenants_create_tenant_model(tenant_id, custom_model_in, cookie_name=cookie_name)

Add a custom model

Add a model only this tenant can see and use, and enable it by default.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.custom_model_config_out import CustomModelConfigOut
from neuland_hub_sdk.models.custom_model_in import CustomModelIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    custom_model_in = neuland_hub_sdk.CustomModelIn() # CustomModelIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Add a custom model
        api_response = api_instance.tenants_create_tenant_model(tenant_id, custom_model_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_tenant_model:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_tenant_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **custom_model_in** | [**CustomModelIn**](CustomModelIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**CustomModelConfigOut**](CustomModelConfigOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant not found. |  -  |
**409** | The name is already taken. |  -  |
**422** | The configuration is incomplete for its hosting. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_create_tenant_tool**
> object tenants_create_tenant_tool(tenant_id, tool_id, cookie_name=cookie_name)

Enable a tool for a tenant

Enable a tool for a tenant (superadmin or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    tool_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tool to enable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Enable a tool for a tenant
        api_response = api_instance.tenants_create_tenant_tool(tenant_id, tool_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_create_tenant_tool:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_create_tenant_tool: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **tool_id** | **UUID**| Public id of the tool to enable. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_delete_scim_connection**
> tenants_delete_scim_connection(tenant_id, connection_id, cookie_name=cookie_name)

Delete a SCIM connection

Its tokens stop working; its users and groups stay, managed in the Hub.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the SCIM connection.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a SCIM connection
        api_instance.tenants_delete_scim_connection(tenant_id, connection_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_delete_scim_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the SCIM connection. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_delete_sso_connection**
> SsoConnectionDeletedOut tenants_delete_sso_connection(tenant_id, connection_id, cookie_name=cookie_name)

Delete an SSO connection

Remove an identity provider: end the sessions signed in through it and
deactivate the users who could sign in only through it (their data stays).
Disabling it instead pauses it and keeps the users active.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.sso_connection_deleted_out import SsoConnectionDeletedOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the connection.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete an SSO connection
        api_response = api_instance.tenants_delete_sso_connection(tenant_id, connection_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_delete_sso_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_delete_sso_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the connection. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**SsoConnectionDeletedOut**](SsoConnectionDeletedOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No tenant or SSO connection exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_delete_tenant**
> tenants_delete_tenant(tenant_id, cookie_name=cookie_name)

Delete a tenant

Delete a tenant by id (superadmin or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant to delete.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a tenant
        api_instance.tenants_delete_tenant(tenant_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_delete_tenant: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant to delete. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required. |  -  |
**404** | No tenant exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_delete_tenant_connector**
> tenants_delete_tenant_connector(tenant_id, connector_id, cookie_name=cookie_name)

Disable a connector for a tenant

Disable a connector for a tenant (superadmin or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connector_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the connector to disable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Disable a connector for a tenant
        api_instance.tenants_delete_tenant_connector(tenant_id, connector_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_delete_tenant_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connector_id** | **UUID**| Public id of the connector to disable. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required. |  -  |
**404** | The connector is not enabled for the tenant. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_delete_tenant_model**
> tenants_delete_tenant_model(tenant_id, model_id, cookie_name=cookie_name)

Disable a model for a tenant

Disable an LLM catalog model for a tenant.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    model_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the LLM catalog model to disable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Disable a model for a tenant
        api_instance.tenants_delete_tenant_model(tenant_id, model_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_delete_tenant_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **model_id** | **UUID**| Public id of the LLM catalog model to disable. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant model association not found. |  -  |
**409** | Would leave the tenant with no usable chat model. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_delete_tenant_tool**
> tenants_delete_tenant_tool(tenant_id, tool_id, cookie_name=cookie_name)

Disable a tool for a tenant

Disable a tool for a tenant (superadmin or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    tool_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tool to disable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Disable a tool for a tenant
        api_instance.tenants_delete_tenant_tool(tenant_id, tool_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_delete_tenant_tool: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **tool_id** | **UUID**| Public id of the tool to disable. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required. |  -  |
**404** | The tool is not enabled for the tenant. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_get_current_tenant**
> TenantOut tenants_get_current_tenant(cookie_name=cookie_name)

Get current tenant

Get the tenant the current user belongs to.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_out import TenantOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get current tenant
        api_response = api_instance.tenants_get_current_tenant(cookie_name=cookie_name)
        print("The response of Tenant->tenants_get_current_tenant:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_get_current_tenant: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TenantOut**](TenantOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_get_scim_connection**
> ScimConnectionOut tenants_get_scim_connection(tenant_id, connection_id, cookie_name=cookie_name)

Get a SCIM connection

One SCIM connection with its tokens (never their values).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.scim_connection_out import ScimConnectionOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the SCIM connection.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get a SCIM connection
        api_response = api_instance.tenants_get_scim_connection(tenant_id, connection_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_get_scim_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_get_scim_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the SCIM connection. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ScimConnectionOut**](ScimConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_get_sso_connection**
> SsoConnectionOut tenants_get_sso_connection(tenant_id, connection_id, cookie_name=cookie_name)

Get an SSO connection

One of the tenant's identity providers, with its last login and error.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.sso_connection_out import SsoConnectionOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the connection.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get an SSO connection
        api_response = api_instance.tenants_get_sso_connection(tenant_id, connection_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_get_sso_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_get_sso_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the connection. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**SsoConnectionOut**](SsoConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No tenant or SSO connection exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_get_tenant_model_config**
> CustomModelConfigOut tenants_get_tenant_model_config(tenant_id, model_id, cookie_name=cookie_name)

Get a custom model's configuration

The saved configuration of one of the tenant's own models, to edit it.
Keys are never returned; `has_api_key` says whether one is stored.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.custom_model_config_out import CustomModelConfigOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    model_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of one of the tenant's models.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get a custom model's configuration
        api_response = api_instance.tenants_get_tenant_model_config(tenant_id, model_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_get_tenant_model_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_get_tenant_model_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **model_id** | **UUID**| Public id of one of the tenant&#39;s models. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**CustomModelConfigOut**](CustomModelConfigOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant or model not found. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_list_scim_connections**
> List[ScimConnectionOut] tenants_list_scim_connections(tenant_id, cookie_name=cookie_name)

List a tenant's SCIM connections

The identity providers that provision the tenant's users over SCIM.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.scim_connection_out import ScimConnectionOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List a tenant's SCIM connections
        api_response = api_instance.tenants_list_scim_connections(tenant_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_list_scim_connections:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_list_scim_connections: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[ScimConnectionOut]**](ScimConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_list_sso_connections**
> List[SsoConnectionOut] tenants_list_sso_connections(tenant_id, cookie_name=cookie_name)

List a tenant's SSO connections

The identity providers the tenant's users sign in with.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.sso_connection_out import SsoConnectionOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List a tenant's SSO connections
        api_response = api_instance.tenants_list_sso_connections(tenant_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_list_sso_connections:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_list_sso_connections: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[SsoConnectionOut]**](SsoConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No tenant or SSO connection exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_list_tenant_models**
> List[TenantModelOut] tenants_list_tenant_models(tenant_id, cookie_name=cookie_name)

List the tenant's models

Every model the tenant can turn on, with its enabled / default state.

In-service platform models plus the models the tenant added itself, each with
its maker, hosting location code, data residency (EU / US / GLOBAL, from the
GDPR flag and the code) and prices per token.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_model_out import TenantModelOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the tenant's models
        api_response = api_instance.tenants_list_tenant_models(tenant_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_list_tenant_models:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_list_tenant_models: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[TenantModelOut]**](TenantModelOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant not found. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_put_tenant_model**
> TenantLLM tenants_put_tenant_model(tenant_id, model_id, cookie_name=cookie_name, tenant_model_in=tenant_model_in)

Enable a model for a tenant

Enable an LLM catalog model for a tenant.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_llm import TenantLLM
from neuland_hub_sdk.models.tenant_model_in import TenantModelIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    model_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the LLM catalog model to enable.
    cookie_name = 'cookie_name_example' # str |  (optional)
    tenant_model_in = neuland_hub_sdk.TenantModelIn() # TenantModelIn |  (optional)

    try:
        # Enable a model for a tenant
        api_response = api_instance.tenants_put_tenant_model(tenant_id, model_id, cookie_name=cookie_name, tenant_model_in=tenant_model_in)
        print("The response of Tenant->tenants_put_tenant_model:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_put_tenant_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **model_id** | **UUID**| Public id of the LLM catalog model to enable. | 
 **cookie_name** | **str**|  | [optional] 
 **tenant_model_in** | [**TenantModelIn**](TenantModelIn.md)|  | [optional] 

### Return type

[**TenantLLM**](TenantLLM.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant or catalog model not found. |  -  |
**409** | Model is out of service, or the tenant has its own model with the same name. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_remove_tenant_library_member**
> tenants_remove_tenant_library_member(library_id, tenant_id, cookie_name=cookie_name)

Unassign a library from a tenant

Remove a library assignment from a tenant (library owner who is tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the library to unassign.
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Unassign a library from a tenant
        api_instance.tenants_remove_tenant_library_member(library_id, tenant_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_remove_tenant_library_member: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **library_id** | **UUID**| Public id of the library to unassign. | 
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Library owner and tenant admin privileges required. |  -  |
**404** | The library is not assigned to the tenant. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_remove_tenant_tarif**
> tenants_remove_tenant_tarif(tenant_id, cookie_name=cookie_name)

Remove a tenant's tariff

End the tenant's active tariff. The tenant is then on no plan, which the
budget gate does not limit.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Remove a tenant's tariff
        api_instance.tenants_remove_tenant_tarif(tenant_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_remove_tenant_tarif: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required; a parent tenant admin may only remove a tariff created within their tenant. |  -  |
**404** | No tenant exists with the given id, or it has no active tariff. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_revoke_scim_token**
> tenants_revoke_scim_token(tenant_id, connection_id, token_id, cookie_name=cookie_name)

Revoke a SCIM bearer token

The IdP gets 401 with this token from now on.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the SCIM connection.
    token_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the token.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Revoke a SCIM bearer token
        api_instance.tenants_revoke_scim_token(tenant_id, connection_id, token_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Tenant->tenants_revoke_scim_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the SCIM connection. | 
 **token_id** | **UUID**| Public id of the token. | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_start_sso_connection_test**
> SsoInitOut tenants_start_sso_connection_test(tenant_id, connection_id, cookie_name=cookie_name)

Start a test login through an SSO connection

The IdP authorize URL of a test login, in any status. Its exchange
(`POST /auth/sso/{slug}/{provider}/exchange`) checks the OAuth client and the
directory and returns `{"test_succeeded": true}`, records it on the connection
and signs nobody in.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.sso_init_out import SsoInitOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the connection.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Start a test login through an SSO connection
        api_response = api_instance.tenants_start_sso_connection_test(tenant_id, connection_id, cookie_name=cookie_name)
        print("The response of Tenant->tenants_start_sso_connection_test:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_start_sso_connection_test: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the connection. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**SsoInitOut**](SsoInitOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No tenant or SSO connection exists with the given id. |  -  |
**503** | The connection&#39;s OAuth client or the redirect URI is not configured. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_test_tenant_model**
> LLMConnectionTestOut tenants_test_tenant_model(tenant_id, custom_model_test_in, cookie_name=cookie_name)

Test a custom model's connection

Send one short request with an unsaved configuration.

With `model_id`, the saved model supplies whatever the payload omits, the
stored key included. A reachable-but-failing configuration returns
`ok=false` with HTTP 200 and the provider's message in `detail`.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.custom_model_test_in import CustomModelTestIn
from neuland_hub_sdk.models.llm_connection_test_out import LLMConnectionTestOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    custom_model_test_in = neuland_hub_sdk.CustomModelTestIn() # CustomModelTestIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Test a custom model's connection
        api_response = api_instance.tenants_test_tenant_model(tenant_id, custom_model_test_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_test_tenant_model:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_test_tenant_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **custom_model_test_in** | [**CustomModelTestIn**](CustomModelTestIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**LLMConnectionTestOut**](LLMConnectionTestOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant or model not found. |  -  |
**422** | The configuration is incomplete for its hosting. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_update_current_tenant**
> TenantOut tenants_update_current_tenant(tenant_update_in, force=force, cookie_name=cookie_name)

Update current tenant

Update the current user's tenant (tenant admin; some fields superadmin-only).

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_out import TenantOut
from neuland_hub_sdk.models.tenant_update_in import TenantUpdateIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_update_in = neuland_hub_sdk.TenantUpdateIn() # TenantUpdateIn | 
    force = False # bool | Allow `domains` or `domain` to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Update current tenant
        api_response = api_instance.tenants_update_current_tenant(tenant_update_in, force=force, cookie_name=cookie_name)
        print("The response of Tenant->tenants_update_current_tenant:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_update_current_tenant: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_update_in** | [**TenantUpdateIn**](TenantUpdateIn.md)|  | 
 **force** | **bool**| Allow &#x60;domains&#x60; or &#x60;domain&#x60; to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. | [optional] [default to False]
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TenantOut**](TenantOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Tenant admin privileges required, or superadmin required to change protected fields. |  -  |
**409** | &#x60;verified_domain_removal&#x60;: &#x60;domains&#x60; or &#x60;domain&#x60; would remove a verified domain; repeat with &#x60;force&#x3D;true&#x60; to remove it. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_update_scim_connection**
> ScimConnectionOut tenants_update_scim_connection(tenant_id, connection_id, scim_connection_update_in, cookie_name=cookie_name)

Update a SCIM connection

Rename, enable or disable (its tokens then get 401), or link another SSO
connection.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.scim_connection_out import ScimConnectionOut
from neuland_hub_sdk.models.scim_connection_update_in import ScimConnectionUpdateIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the SCIM connection.
    scim_connection_update_in = neuland_hub_sdk.ScimConnectionUpdateIn() # ScimConnectionUpdateIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Update a SCIM connection
        api_response = api_instance.tenants_update_scim_connection(tenant_id, connection_id, scim_connection_update_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_update_scim_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_update_scim_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the SCIM connection. | 
 **scim_connection_update_in** | [**ScimConnectionUpdateIn**](ScimConnectionUpdateIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ScimConnectionOut**](ScimConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No such tenant or SCIM connection. |  -  |
**409** | The name is taken, or two tokens are already live. |  -  |
**422** | The SSO connection is not the tenant&#39;s. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_update_sso_connection**
> SsoConnectionOut tenants_update_sso_connection(tenant_id, connection_id, sso_connection_update_in, cookie_name=cookie_name)

Update an SSO connection

Rename, activate or disable (ending its sessions: see `sessions_ended`),
change the own client, the JIT rule or the linked domains. The issuer cannot
change. A new OAuth client needs a new test login before a draft activates.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.sso_connection_out import SsoConnectionOut
from neuland_hub_sdk.models.sso_connection_update_in import SsoConnectionUpdateIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    connection_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the connection.
    sso_connection_update_in = neuland_hub_sdk.SsoConnectionUpdateIn() # SsoConnectionUpdateIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Update an SSO connection
        api_response = api_instance.tenants_update_sso_connection(tenant_id, connection_id, sso_connection_update_in, cookie_name=cookie_name)
        print("The response of Tenant->tenants_update_sso_connection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_update_sso_connection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **connection_id** | **UUID**| Public id of the connection. | 
 **sso_connection_update_in** | [**SsoConnectionUpdateIn**](SsoConnectionUpdateIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**SsoConnectionOut**](SsoConnectionOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_IDENTITY required. |  -  |
**404** | No tenant or SSO connection exists with the given id. |  -  |
**409** | The issuer is taken, a domain is linked to another connection (&#x60;sso_domain_taken&#x60;), or a draft is activated without a test login (&#x60;sso_connection_untested&#x60;). |  -  |
**422** | Invalid issuer (https only) or provider, an own client without a secret, a domain that is not the tenant&#39;s, or an unverified domain linked by a tenant admin (&#x60;sso_domain_unverified&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_update_tenant**
> TenantOut tenants_update_tenant(tenant_id, tenant_update_in, force=force, cookie_name=cookie_name)

Update a tenant

Update a tenant by id (superadmin or parent tenant admin).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_out import TenantOut
from neuland_hub_sdk.models.tenant_update_in import TenantUpdateIn
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant to update.
    tenant_update_in = neuland_hub_sdk.TenantUpdateIn() # TenantUpdateIn | 
    force = False # bool | Allow `domains` or `domain` to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Update a tenant
        api_response = api_instance.tenants_update_tenant(tenant_id, tenant_update_in, force=force, cookie_name=cookie_name)
        print("The response of Tenant->tenants_update_tenant:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_update_tenant: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant to update. | 
 **tenant_update_in** | [**TenantUpdateIn**](TenantUpdateIn.md)|  | 
 **force** | **bool**| Allow &#x60;domains&#x60; or &#x60;domain&#x60; to remove a verified domain, dropping its verification. Without it such a request fails with 409; unverified domains are removed either way. | [optional] [default to False]
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TenantOut**](TenantOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Superadmin or parent tenant admin required; some fields require superadmin. |  -  |
**404** | No tenant exists with the given id. |  -  |
**409** | &#x60;verified_domain_removal&#x60;: &#x60;domains&#x60; or &#x60;domain&#x60; would remove a verified domain; repeat with &#x60;force&#x3D;true&#x60; to remove it. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_update_tenant_model**
> CustomModelConfigOut tenants_update_tenant_model(tenant_id, model_id, custom_model_update, cookie_name=cookie_name)

Edit a custom model

Change one of the tenant's own models; platform models are read-only.

Omitted fields keep their value, an omitted key keeps the stored one.
Changing `hosting` drops the stored key, so send the new one with it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.custom_model_config_out import CustomModelConfigOut
from neuland_hub_sdk.models.custom_model_update import CustomModelUpdate
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    model_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of one of the tenant's models.
    custom_model_update = neuland_hub_sdk.CustomModelUpdate() # CustomModelUpdate | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Edit a custom model
        api_response = api_instance.tenants_update_tenant_model(tenant_id, model_id, custom_model_update, cookie_name=cookie_name)
        print("The response of Tenant->tenants_update_tenant_model:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_update_tenant_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **model_id** | **UUID**| Public id of one of the tenant&#39;s models. | 
 **custom_model_update** | [**CustomModelUpdate**](CustomModelUpdate.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**CustomModelConfigOut**](CustomModelConfigOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | MANAGE_TENANT_MODELS required for the target tenant. |  -  |
**404** | Tenant or model not found. |  -  |
**409** | The name is already taken. |  -  |
**422** | The configuration is incomplete for its hosting. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_verify_current_tenant_domain**
> TenantDomainOut tenants_verify_current_tenant_domain(domain, cookie_name=cookie_name)

Verify a domain of the current tenant via DNS

Look up the TXT record at `_neuland-verification.<domain>`. On a verified
or lapsed domain this checks again; a match clears the lapse.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant import Tenant
from neuland_hub_sdk.models.tenant_domain_out import TenantDomainOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Tenant(api_client)
    domain = 'domain_example' # str | Email domain to verify.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Verify a domain of the current tenant via DNS
        api_response = api_instance.tenants_verify_current_tenant_domain(domain, cookie_name=cookie_name)
        print("The response of Tenant->tenants_verify_current_tenant_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Tenant->tenants_verify_current_tenant_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain** | **str**| Email domain to verify. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TenantDomainOut**](TenantDomainOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | &#x60;domain_not_claimed&#x60;: the tenant has not claimed the domain. |  -  |
**422** | &#x60;txt_not_found&#x60;: the TXT record was not found; &#x60;invalid_domain&#x60;: not a valid domain. |  -  |
**429** | &#x60;verify_rate_limited&#x60;: the domain was checked moments ago; retry after &#x60;Retry-After&#x60; seconds. |  -  |
**503** | &#x60;dns_unavailable&#x60;: the DNS record could not be checked; try again. |  -  |
**403** | Tenant admin privileges required. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

