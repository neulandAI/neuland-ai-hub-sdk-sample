# neuland_hub_sdk.PromptRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_prompts**](PromptRead.md#v1_list_prompts) | **GET** /v1/read/prompts | List the prompts the caller may read


# **v1_list_prompts**
> object v1_list_prompts(search=search, is_public=is_public, created_from=created_from, created_to=created_to, limit=limit, offset=offset, count=count, cookie_name=cookie_name)

List the prompts the caller may read

The caller's own, shared and public prompts, newest first.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt_read import PromptRead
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
    api_instance = PromptRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    is_public = True # bool | True: only public prompts; false: only private. (optional)
    created_from = '2013-10-20T19:20:30+01:00' # datetime | Only prompts created at or after this time. (optional)
    created_to = '2013-10-20T19:20:30+01:00' # datetime | Only prompts created at or before this time. (optional)
    limit = 50 # int | Page size, at most 200. (optional) (default to 50)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    count = False # bool | Return only {'count': n} for the same filters. (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the prompts the caller may read
        api_response = api_instance.v1_list_prompts(search=search, is_public=is_public, created_from=created_from, created_to=created_to, limit=limit, offset=offset, count=count, cookie_name=cookie_name)
        print("The response of PromptRead->v1_list_prompts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PromptRead->v1_list_prompts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **is_public** | **bool**| True: only public prompts; false: only private. | [optional] 
 **created_from** | **datetime**| Only prompts created at or after this time. | [optional] 
 **created_to** | **datetime**| Only prompts created at or before this time. | [optional] 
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

