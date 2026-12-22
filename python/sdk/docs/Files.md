# neuland_hub_sdk.Files

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**files_download_file**](Files.md#files_download_file) | **GET** /files/{file_id} | Download a file
[**files_presigned_file_url**](Files.md#files_presigned_file_url) | **GET** /files/{file_id}/url | Get a short-lived direct download URL for a file


# **files_download_file**
> bytes files_download_file(file_id, cookie_name=cookie_name)

Download a file

Stream a stored file to authorized callers, honoring byte ranges.

Content-Length + Accept-Ranges are what let <video>/<audio> start playing
and seek instead of buffering the whole blob.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.files import Files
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
    api_instance = Files(api_client)
    file_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Download a file
        api_response = api_instance.files_download_file(file_id, cookie_name=cookie_name)
        print("The response of Files->files_download_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Files->files_download_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**bytes**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Caller may not access this file, or an API-key or Entra caller may not download while the tenant&#39;s downloads are off. |  -  |
**404** | No file exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **files_presigned_file_url**
> DirectFileUrl files_presigned_file_url(file_id, cookie_name=cookie_name)

Get a short-lived direct download URL for a file

Short-lived read-only URL for streaming media straight from storage.
`url` is null for space files, which only the proxied stream can serve.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.files import Files
from neuland_hub_sdk.models.direct_file_url import DirectFileUrl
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
    api_instance = Files(api_client)
    file_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get a short-lived direct download URL for a file
        api_response = api_instance.files_presigned_file_url(file_id, cookie_name=cookie_name)
        print("The response of Files->files_presigned_file_url:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Files->files_presigned_file_url: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**DirectFileUrl**](DirectFileUrl.md)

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
**403** | Caller may not access this file, or an API-key or Entra caller may not download while the tenant&#39;s downloads are off. |  -  |
**404** | No file exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

