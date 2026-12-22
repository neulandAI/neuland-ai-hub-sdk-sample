# neuland_hub_sdk.Default

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**version_version**](Default.md#version_version) | **GET** /version | Version


# **version_version**
> object version_version()

Version

Returns version information about the deployed application.

### Example


```python
import neuland_hub_sdk
from neuland_hub_sdk.api.default import Default
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Default(api_client)

    try:
        # Version
        api_response = api_instance.version_version()
        print("The response of Default->version_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Default->version_version: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

