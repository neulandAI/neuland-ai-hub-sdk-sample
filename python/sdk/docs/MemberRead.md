# neuland_hub_sdk.MemberRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_members**](MemberRead.md#v1_list_members) | **GET** /v1/read/{object_type}/{object_id}/members | List an object&#39;s members with their tiers


# **v1_list_members**
> List[MemberOut] v1_list_members(object_type, object_id, cookie_name=cookie_name)

List an object's members with their tiers

Every DIRECT member (users and groups); visible to any member. Inherited
access is not listed.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.member_read import MemberRead
from neuland_hub_sdk.models.member_out import MemberOut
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
    api_instance = MemberRead(api_client)
    object_type = 'object_type_example' # str | One of: assistant, project, library, prompt, workflow, routine, app, chat, collection, space, artifact.
    object_id = 'object_id_example' # str | Public id (UUID) of the object; the internal integer id is still accepted.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List an object's members with their tiers
        api_response = api_instance.v1_list_members(object_type, object_id, cookie_name=cookie_name)
        print("The response of MemberRead->v1_list_members:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MemberRead->v1_list_members: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_type** | **str**| One of: assistant, project, library, prompt, workflow, routine, app, chat, collection, space, artifact. | 
 **object_id** | **str**| Public id (UUID) of the object; the internal integer id is still accepted. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[MemberOut]**](MemberOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**404** | No such object reachable by the caller, or not a member type. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

