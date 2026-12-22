# neuland_hub_sdk.AppRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_get_app**](AppRead.md#v1_get_app) | **GET** /v1/read/apps/{public_id} | One app, if the caller may read it
[**v1_list_apps**](AppRead.md#v1_list_apps) | **GET** /v1/read/apps | List the apps the caller may read


# **v1_get_app**
> object v1_get_app(public_id, cookie_name=cookie_name)

One app, if the caller may read it

The app with the caller's tier and the creator's display name.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.app_read import AppRead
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
    api_instance = AppRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One app, if the caller may read it
        api_response = api_instance.v1_get_app(public_id, cookie_name=cookie_name)
        print("The response of AppRead->v1_get_app:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppRead->v1_get_app: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_id** | **UUID**|  | 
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
**404** | Missing, in another tenant, or not readable by the caller. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_list_apps**
> object v1_list_apps(search=search, id=id, native_app_id=native_app_id, limit=limit, offset=offset, count=count, with_access=with_access, cookie_name=cookie_name)

List the apps the caller may read

Visible apps with the caller's tier and the creator's display name.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.app_read import AppRead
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
    api_instance = AppRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    id = 56 # int | Only this numeric app id. (optional)
    native_app_id = 56 # int | Only the native app with this id. (optional)
    limit = 200 # int | Page size, at most 200. (optional) (default to 200)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    count = False # bool | Return only {'count': n} for the same filters. (optional) (default to False)
    with_access = False # bool | Embed each app's access matrix (users, groups). (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the apps the caller may read
        api_response = api_instance.v1_list_apps(search=search, id=id, native_app_id=native_app_id, limit=limit, offset=offset, count=count, with_access=with_access, cookie_name=cookie_name)
        print("The response of AppRead->v1_list_apps:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppRead->v1_list_apps: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **id** | **int**| Only this numeric app id. | [optional] 
 **native_app_id** | **int**| Only the native app with this id. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 200]
 **offset** | **int**| Rows to skip. | [optional] [default to 0]
 **count** | **bool**| Return only {&#39;count&#39;: n} for the same filters. | [optional] [default to False]
 **with_access** | **bool**| Embed each app&#39;s access matrix (users, groups). | [optional] [default to False]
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
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

