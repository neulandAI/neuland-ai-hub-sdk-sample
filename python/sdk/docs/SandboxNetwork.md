# neuland_hub_sdk.SandboxNetwork

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**sandboxnetwork_read_sandbox_network_rules**](SandboxNetwork.md#sandboxnetwork_read_sandbox_network_rules) | **GET** /sandbox-network/rules | The sandbox network rules of the tenant&#39;s groups and people
[**sandboxnetwork_set_sandbox_network_rule**](SandboxNetwork.md#sandboxnetwork_set_sandbox_network_rule) | **PUT** /sandbox-network/rules | Set the sandbox network rule of a group or a person


# **sandboxnetwork_read_sandbox_network_rules**
> List[SandboxNetworkRuleRow] sandboxnetwork_read_sandbox_network_rules(cookie_name=cookie_name)

The sandbox network rules of the tenant's groups and people

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.sandbox_network import SandboxNetwork
from neuland_hub_sdk.models.sandbox_network_rule_row import SandboxNetworkRuleRow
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
    api_instance = SandboxNetwork(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The sandbox network rules of the tenant's groups and people
        api_response = api_instance.sandboxnetwork_read_sandbox_network_rules(cookie_name=cookie_name)
        print("The response of SandboxNetwork->sandboxnetwork_read_sandbox_network_rules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SandboxNetwork->sandboxnetwork_read_sandbox_network_rules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[SandboxNetworkRuleRow]**](SandboxNetworkRuleRow.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**403** | Tenant admin privileges required. |  -  |
**404** | No such group or person in the caller&#39;s tenant. |  -  |
**409** | This deployment&#39;s nnext does not read the Hub&#39;s switches. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **sandboxnetwork_set_sandbox_network_rule**
> SandboxNetworkRuleOut sandboxnetwork_set_sandbox_network_rule(sandbox_network_rule_in, cookie_name=cookie_name)

Set the sandbox network rule of a group or a person

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.sandbox_network import SandboxNetwork
from neuland_hub_sdk.models.sandbox_network_rule_in import SandboxNetworkRuleIn
from neuland_hub_sdk.models.sandbox_network_rule_out import SandboxNetworkRuleOut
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
    api_instance = SandboxNetwork(api_client)
    sandbox_network_rule_in = neuland_hub_sdk.SandboxNetworkRuleIn() # SandboxNetworkRuleIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Set the sandbox network rule of a group or a person
        api_response = api_instance.sandboxnetwork_set_sandbox_network_rule(sandbox_network_rule_in, cookie_name=cookie_name)
        print("The response of SandboxNetwork->sandboxnetwork_set_sandbox_network_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SandboxNetwork->sandboxnetwork_set_sandbox_network_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **sandbox_network_rule_in** | [**SandboxNetworkRuleIn**](SandboxNetworkRuleIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**SandboxNetworkRuleOut**](SandboxNetworkRuleOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**403** | Tenant admin privileges required. |  -  |
**404** | No such group or person in the caller&#39;s tenant. |  -  |
**409** | This deployment&#39;s nnext does not read the Hub&#39;s switches. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

