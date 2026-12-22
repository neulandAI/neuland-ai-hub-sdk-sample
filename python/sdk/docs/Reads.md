# neuland_hub_sdk.Reads

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_routine_approvals**](Reads.md#v1_list_routine_approvals) | **GET** /v1/read/routine-approvals | Pending approvals the caller may see
[**v1_list_routine_runs**](Reads.md#v1_list_routine_runs) | **GET** /v1/read/routine-runs | A readable routine&#39;s runs, newest first
[**v1_list_routines**](Reads.md#v1_list_routines) | **GET** /v1/read/routines | The routines the caller may read


# **v1_list_routine_approvals**
> object v1_list_routine_approvals(cookie_name=cookie_name)

Pending approvals the caller may see

Of routines the caller reads: those they may decide, and those of routines they
sponsor, newest first.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.reads import Reads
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
    api_instance = Reads(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Pending approvals the caller may see
        api_response = api_instance.v1_list_routine_approvals(cookie_name=cookie_name)
        print("The response of Reads->v1_list_routine_approvals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Reads->v1_list_routine_approvals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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

# **v1_list_routine_runs**
> object v1_list_routine_runs(routine, run=run, limit=limit, cookie_name=cookie_name)

A readable routine's runs, newest first

`run_id` and `run` per run, with `run` that one run with its `detail` too; none
for a routine the caller may not read.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.reads import Reads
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
    api_instance = Reads(api_client)
    routine = 'routine_example' # str | The routine's id.
    run = 'run_example' # str | Only this run, in full. (optional)
    limit = 20 # int | Page size, at most 200. (optional) (default to 20)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # A readable routine's runs, newest first
        api_response = api_instance.v1_list_routine_runs(routine, run=run, limit=limit, cookie_name=cookie_name)
        print("The response of Reads->v1_list_routine_runs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Reads->v1_list_routine_runs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine** | **str**| The routine&#39;s id. | 
 **run** | **str**| Only this run, in full. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 20]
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

# **v1_list_routines**
> object v1_list_routines(cookie_name=cookie_name)

The routines the caller may read

Newest first, once nnext has pushed them, each with the caller's strongest role,
whether their own grant lets them run it, and the arming asks its triggers that are
off wait on (`arm_requests`).

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.reads import Reads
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
    api_instance = Reads(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The routines the caller may read
        api_response = api_instance.v1_list_routines(cookie_name=cookie_name)
        print("The response of Reads->v1_list_routines:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Reads->v1_list_routines: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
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

