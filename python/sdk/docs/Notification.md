# neuland_hub_sdk.Notification

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_get_tenant_email_delay**](Notification.md#v1_get_tenant_email_delay) | **GET** /v1/notifications/tenant-email-delay | Get Tenant Email Delay
[**v1_get_tenant_preferences**](Notification.md#v1_get_tenant_preferences) | **GET** /v1/notifications/tenant-preferences | Get Tenant Preferences
[**v1_put_tenant_email_delay**](Notification.md#v1_put_tenant_email_delay) | **PUT** /v1/notifications/tenant-email-delay | Put Tenant Email Delay
[**v1_put_tenant_preferences**](Notification.md#v1_put_tenant_preferences) | **PUT** /v1/notifications/tenant-preferences | Put Tenant Preferences


# **v1_get_tenant_email_delay**
> EmailDelayOut v1_get_tenant_email_delay(cookie_name=cookie_name)

Get Tenant Email Delay

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.notification import Notification
from neuland_hub_sdk.models.email_delay_out import EmailDelayOut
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
    api_instance = Notification(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get Tenant Email Delay
        api_response = api_instance.v1_get_tenant_email_delay(cookie_name=cookie_name)
        print("The response of Notification->v1_get_tenant_email_delay:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Notification->v1_get_tenant_email_delay: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**EmailDelayOut**](EmailDelayOut.md)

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

# **v1_get_tenant_preferences**
> List[TenantCellOut] v1_get_tenant_preferences(cookie_name=cookie_name)

Get Tenant Preferences

Each switch the organisation has, with its default for its users.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.notification import Notification
from neuland_hub_sdk.models.tenant_cell_out import TenantCellOut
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
    api_instance = Notification(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get Tenant Preferences
        api_response = api_instance.v1_get_tenant_preferences(cookie_name=cookie_name)
        print("The response of Notification->v1_get_tenant_preferences:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Notification->v1_get_tenant_preferences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[TenantCellOut]**](TenantCellOut.md)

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

# **v1_put_tenant_email_delay**
> v1_put_tenant_email_delay(email_delay_in, cookie_name=cookie_name)

Put Tenant Email Delay

Set the wait for the organisation's users who have not chosen their own.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.notification import Notification
from neuland_hub_sdk.models.email_delay_in import EmailDelayIn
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
    api_instance = Notification(api_client)
    email_delay_in = neuland_hub_sdk.EmailDelayIn() # EmailDelayIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Put Tenant Email Delay
        api_instance.v1_put_tenant_email_delay(email_delay_in, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Notification->v1_put_tenant_email_delay: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email_delay_in** | [**EmailDelayIn**](EmailDelayIn.md)|  | 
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

# **v1_put_tenant_preferences**
> v1_put_tenant_preferences(tenant_cells_in, cookie_name=cookie_name)

Put Tenant Preferences

Set the organisation's defaults; a locked cell overrides its users' choice.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.notification import Notification
from neuland_hub_sdk.models.tenant_cells_in import TenantCellsIn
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
    api_instance = Notification(api_client)
    tenant_cells_in = neuland_hub_sdk.TenantCellsIn() # TenantCellsIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Put Tenant Preferences
        api_instance.v1_put_tenant_preferences(tenant_cells_in, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Notification->v1_put_tenant_preferences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tenant_cells_in** | [**TenantCellsIn**](TenantCellsIn.md)|  | 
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

