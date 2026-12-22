# neuland_hub_sdk.Favorite

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**favorites_add_favorite**](Favorite.md#favorites_add_favorite) | **PUT** /favorites/{item_type}/{item_id} | Star an item
[**favorites_remove_favorite**](Favorite.md#favorites_remove_favorite) | **DELETE** /favorites/{item_type}/{item_id} | Unstar an item


# **favorites_add_favorite**
> favorites_add_favorite(item_type, item_id, cookie_name=cookie_name)

Star an item

Star an item the caller can read. Starring it again changes nothing.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.favorite import Favorite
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
    api_instance = Favorite(api_client)
    item_type = 'item_type_example' # str | Kind of item.
    item_id = 'item_id_example' # str | The item's public id, or a routine's id for a routine.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Star an item
        api_instance.favorites_add_favorite(item_type, item_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Favorite->favorites_add_favorite: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_type** | **str**| Kind of item. | 
 **item_id** | **str**| The item&#39;s public id, or a routine&#39;s id for a routine. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Successful Response |  -  |
**404** | No such item, or the caller cannot read it. |  -  |
**422** | The caller already has 500 favourites. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **favorites_remove_favorite**
> favorites_remove_favorite(item_type, item_id, cookie_name=cookie_name)

Unstar an item

Unstar an item. Works without access to it, and on one never starred; only
a malformed id is a 404.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.favorite import Favorite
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
    api_instance = Favorite(api_client)
    item_type = 'item_type_example' # str | Kind of item.
    item_id = 'item_id_example' # str | The item's public id, or a routine's id for a routine.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Unstar an item
        api_instance.favorites_remove_favorite(item_type, item_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Favorite->favorites_remove_favorite: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **item_type** | **str**| Kind of item. | 
 **item_id** | **str**| The item&#39;s public id, or a routine&#39;s id for a routine. | 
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
**404** | No such item, or the caller cannot read it. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

