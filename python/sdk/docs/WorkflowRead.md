# neuland_hub_sdk.WorkflowRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_get_workflow**](WorkflowRead.md#v1_get_workflow) | **GET** /v1/read/workflows/{public_id} | One workflow, if readable
[**v1_get_workflow_run**](WorkflowRead.md#v1_get_workflow_run) | **GET** /v1/read/workflow-runs/{public_id} | One run with its node stats
[**v1_list_workflow_runs**](WorkflowRead.md#v1_list_workflow_runs) | **GET** /v1/read/workflow-runs | Run history of one workflow
[**v1_list_workflows**](WorkflowRead.md#v1_list_workflows) | **GET** /v1/read/workflows | List the workflows the caller may read


# **v1_get_workflow**
> object v1_get_workflow(public_id, cookie_name=cookie_name)

One workflow, if readable

The workflow with the caller's tier and its newest run.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.workflow_read import WorkflowRead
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
    api_instance = WorkflowRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One workflow, if readable
        api_response = api_instance.v1_get_workflow(public_id, cookie_name=cookie_name)
        print("The response of WorkflowRead->v1_get_workflow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkflowRead->v1_get_workflow: %s\n" % e)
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

# **v1_get_workflow_run**
> object v1_get_workflow_run(public_id, cookie_name=cookie_name)

One run with its node stats

The run with counts of its started, completed and failed nodes.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.workflow_read import WorkflowRead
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
    api_instance = WorkflowRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One run with its node stats
        api_response = api_instance.v1_get_workflow_run(public_id, cookie_name=cookie_name)
        print("The response of WorkflowRead->v1_get_workflow_run:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkflowRead->v1_get_workflow_run: %s\n" % e)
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

# **v1_list_workflow_runs**
> object v1_list_workflow_runs(workflow, status=status, limit=limit, offset=offset, cookie_name=cookie_name)

Run history of one workflow

Runs newest first; readable exactly when the workflow is.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.workflow_read import WorkflowRead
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
    api_instance = WorkflowRead(api_client)
    workflow = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | The workflow's public id.
    status = ['status_example'] # List[str] | Keep only runs in these states. (optional)
    limit = 20 # int | Page size, at most 200. (optional) (default to 20)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Run history of one workflow
        api_response = api_instance.v1_list_workflow_runs(workflow, status=status, limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of WorkflowRead->v1_list_workflow_runs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkflowRead->v1_list_workflow_runs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workflow** | **UUID**| The workflow&#39;s public id. | 
 **status** | [**List[str]**](str.md)| Keep only runs in these states. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 20]
 **offset** | **int**| Rows to skip. | [optional] [default to 0]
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

# **v1_list_workflows**
> object v1_list_workflows(search=search, chat=chat, limit=limit, offset=offset, cookie_name=cookie_name)

List the workflows the caller may read

Visible workflows, most recently updated first, each with its newest run.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.workflow_read import WorkflowRead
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
    api_instance = WorkflowRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    chat = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Only this chat's workflow. (optional)
    limit = 50 # int | Page size, at most 200. (optional) (default to 50)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the workflows the caller may read
        api_response = api_instance.v1_list_workflows(search=search, chat=chat, limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of WorkflowRead->v1_list_workflows:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WorkflowRead->v1_list_workflows: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **chat** | **UUID**| Only this chat&#39;s workflow. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 50]
 **offset** | **int**| Rows to skip. | [optional] [default to 0]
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

