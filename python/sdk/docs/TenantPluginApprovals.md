# neuland_hub_sdk.TenantPluginApprovals

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**tenants_delete_plugin_approval**](TenantPluginApprovals.md#tenants_delete_plugin_approval) | **DELETE** /tenants/{tenant_id}/plugins/{tool_id}/approval | Remove a tenant&#39;s approval for a plugin (nnext&#39;s own rule applies)
[**tenants_list_plugin_approvals**](TenantPluginApprovals.md#tenants_list_plugin_approvals) | **GET** /tenants/{tenant_id}/plugins/approvals | List a tenant&#39;s plugin approvals
[**tenants_set_plugin_approval**](TenantPluginApprovals.md#tenants_set_plugin_approval) | **PUT** /tenants/{tenant_id}/plugins/{tool_id}/approval | Set a tenant&#39;s approval for a plugin


# **tenants_delete_plugin_approval**
> tenants_delete_plugin_approval(tenant_id, tool_id, cookie_name=cookie_name)

Remove a tenant's approval for a plugin (nnext's own rule applies)

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant_plugin_approvals import TenantPluginApprovals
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
    api_instance = TenantPluginApprovals(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    tool_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the plugin's tool row.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Remove a tenant's approval for a plugin (nnext's own rule applies)
        api_instance.tenants_delete_plugin_approval(tenant_id, tool_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling TenantPluginApprovals->tenants_delete_plugin_approval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **tool_id** | **UUID**| Public id of the plugin&#39;s tool row. | 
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
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_list_plugin_approvals**
> List[PluginApprovalOut] tenants_list_plugin_approvals(tenant_id, cookie_name=cookie_name)

List a tenant's plugin approvals

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant_plugin_approvals import TenantPluginApprovals
from neuland_hub_sdk.models.plugin_approval_out import PluginApprovalOut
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
    api_instance = TenantPluginApprovals(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List a tenant's plugin approvals
        api_response = api_instance.tenants_list_plugin_approvals(tenant_id, cookie_name=cookie_name)
        print("The response of TenantPluginApprovals->tenants_list_plugin_approvals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TenantPluginApprovals->tenants_list_plugin_approvals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[PluginApprovalOut]**](PluginApprovalOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tenants_set_plugin_approval**
> tenants_set_plugin_approval(tenant_id, tool_id, plugin_approval_in, cookie_name=cookie_name)

Set a tenant's approval for a plugin

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.tenant_plugin_approvals import TenantPluginApprovals
from neuland_hub_sdk.models.plugin_approval_in import PluginApprovalIn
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
    api_instance = TenantPluginApprovals(api_client)
    tenant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the tenant.
    tool_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the plugin's tool row.
    plugin_approval_in = neuland_hub_sdk.PluginApprovalIn() # PluginApprovalIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Set a tenant's approval for a plugin
        api_instance.tenants_set_plugin_approval(tenant_id, tool_id, plugin_approval_in, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling TenantPluginApprovals->tenants_set_plugin_approval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_id** | **UUID**| Public id of the tenant. | 
 **tool_id** | **UUID**| Public id of the plugin&#39;s tool row. | 
 **plugin_approval_in** | [**PluginApprovalIn**](PluginApprovalIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

