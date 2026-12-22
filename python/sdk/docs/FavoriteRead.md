# neuland_hub_sdk.FavoriteRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_favorites**](FavoriteRead.md#v1_list_favorites) | **GET** /v1/read/favorites | List the caller&#39;s favourites


# **v1_list_favorites**
> object v1_list_favorites(type=type, cookie_name=cookie_name)

List the caller's favourites

The caller's favourites whose item they can still read, newest first, each
with the item's kind (`type`), id (a public id, or a routine's id), current
`name` and when it was starred (`created_at`). An item the caller lost access to
is left out, and comes back when access returns.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.favorite_read import FavoriteRead
from neuland_hub_sdk.models.item_type import ItemType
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
    api_instance = FavoriteRead(api_client)
    type = [neuland_hub_sdk.ItemType()] # List[ItemType] | Only favourites of these kinds. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the caller's favourites
        api_response = api_instance.v1_list_favorites(type=type, cookie_name=cookie_name)
        print("The response of FavoriteRead->v1_list_favorites:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FavoriteRead->v1_list_favorites: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **type** | [**List[ItemType]**](ItemType.md)| Only favourites of these kinds. | [optional] 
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

