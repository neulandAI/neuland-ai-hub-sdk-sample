# neuland_hub_sdk.ProjectRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_get_project**](ProjectRead.md#v1_get_project) | **GET** /v1/read/projects/{public_id} | One project, if the caller may read it
[**v1_list_projects**](ProjectRead.md#v1_list_projects) | **GET** /v1/read/projects | List the projects the caller may read


# **v1_get_project**
> object v1_get_project(public_id, cookie_name=cookie_name)

One project, if the caller may read it

The project row plus the caller's tier and its linked library ids.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.project_read import ProjectRead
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
    api_instance = ProjectRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One project, if the caller may read it
        api_response = api_instance.v1_get_project(public_id, cookie_name=cookie_name)
        print("The response of ProjectRead->v1_get_project:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectRead->v1_get_project: %s\n" % e)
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

# **v1_list_projects**
> object v1_list_projects(search=search, id=id, ownership=ownership, created_from=created_from, created_to=created_to, sort=sort, limit=limit, offset=offset, count=count, cookie_name=cookie_name)

List the projects the caller may read

Visible projects with the caller's tier and their chat and document counts,
ordered by `sort` (newest first by default).

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.project_read import ProjectRead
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
    api_instance = ProjectRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    id = [56] # List[int] | Only these numeric ids. (optional)
    ownership = 'ownership_example' # str | mine: created by the caller; shared: created by others. (optional)
    created_from = '2013-10-20T19:20:30+01:00' # datetime | Only projects created at or after this time. (optional)
    created_to = '2013-10-20T19:20:30+01:00' # datetime | Only projects created at or before this time. (optional)
    sort = 'sort_example' # str | recently_used: latest chat activity, else creation; recently_created: newest first; most_documents; name_asc. (optional)
    limit = 50 # int | Page size, at most 200. (optional) (default to 50)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    count = False # bool | Return only {'count': n} for the same filters. (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the projects the caller may read
        api_response = api_instance.v1_list_projects(search=search, id=id, ownership=ownership, created_from=created_from, created_to=created_to, sort=sort, limit=limit, offset=offset, count=count, cookie_name=cookie_name)
        print("The response of ProjectRead->v1_list_projects:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProjectRead->v1_list_projects: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **id** | [**List[int]**](int.md)| Only these numeric ids. | [optional] 
 **ownership** | **str**| mine: created by the caller; shared: created by others. | [optional] 
 **created_from** | **datetime**| Only projects created at or after this time. | [optional] 
 **created_to** | **datetime**| Only projects created at or before this time. | [optional] 
 **sort** | **str**| recently_used: latest chat activity, else creation; recently_created: newest first; most_documents; name_asc. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 50]
 **offset** | **int**| Rows to skip. | [optional] [default to 0]
 **count** | **bool**| Return only {&#39;count&#39;: n} for the same filters. | [optional] [default to False]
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

