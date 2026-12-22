# neuland_hub_sdk.AssistantRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_assistant_groups**](AssistantRead.md#v1_assistant_groups) | **GET** /v1/read/assistants/{public_id}/groups | The assistant&#39;s group grants
[**v1_assistant_members**](AssistantRead.md#v1_assistant_members) | **GET** /v1/read/assistants/{public_id}/members | The assistant&#39;s user members
[**v1_assistant_versions**](AssistantRead.md#v1_assistant_versions) | **GET** /v1/read/assistants/{public_id}/versions | The assistant&#39;s version history
[**v1_get_assistant**](AssistantRead.md#v1_get_assistant) | **GET** /v1/read/assistants/{public_id} | One assistant, if the caller may read it
[**v1_list_assistants**](AssistantRead.md#v1_list_assistants) | **GET** /v1/read/assistants | List the assistants the caller may read
[**v1_my_memberships**](AssistantRead.md#v1_my_memberships) | **GET** /v1/read/assistants/my-memberships | The caller&#39;s own assistant memberships
[**v1_recently_used**](AssistantRead.md#v1_recently_used) | **GET** /v1/read/assistants/recently-used | Assistants the caller chatted with lately


# **v1_assistant_groups**
> object v1_assistant_groups(public_id, cookie_name=cookie_name)

The assistant's group grants

The groups with a grant on it; needs a grant, not just tenant sharing.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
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
    api_instance = AssistantRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The assistant's group grants
        api_response = api_instance.v1_assistant_groups(public_id, cookie_name=cookie_name)
        print("The response of AssistantRead->v1_assistant_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_assistant_groups: %s\n" % e)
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

# **v1_assistant_members**
> object v1_assistant_members(public_id, cookie_name=cookie_name)

The assistant's user members

The user members and how each joined; needs a grant, not just tenant sharing.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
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
    api_instance = AssistantRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The assistant's user members
        api_response = api_instance.v1_assistant_members(public_id, cookie_name=cookie_name)
        print("The response of AssistantRead->v1_assistant_members:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_assistant_members: %s\n" % e)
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

# **v1_assistant_versions**
> List[AssistantVersionOut] v1_assistant_versions(public_id, cookie_name=cookie_name)

The assistant's version history

Newest first, each with its model's name; for the creator and editors, who may
restore one. Seeing the whole tenant is not enough.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
from neuland_hub_sdk.models.assistant_version_out import AssistantVersionOut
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
    api_instance = AssistantRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The assistant's version history
        api_response = api_instance.v1_assistant_versions(public_id, cookie_name=cookie_name)
        print("The response of AssistantRead->v1_assistant_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_assistant_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[AssistantVersionOut]**](AssistantVersionOut.md)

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

# **v1_get_assistant**
> object v1_get_assistant(public_id, cookie_name=cookie_name)

One assistant, if the caller may read it

The assistant with the caller's tier; tenant sharing is enough to read it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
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
    api_instance = AssistantRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One assistant, if the caller may read it
        api_response = api_instance.v1_get_assistant(public_id, cookie_name=cookie_name)
        print("The response of AssistantRead->v1_get_assistant:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_get_assistant: %s\n" % e)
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

# **v1_list_assistants**
> object v1_list_assistants(search=search, id=id, ownership=ownership, tag_id=tag_id, hide_deleting=hide_deleting, sort=sort, limit=limit, offset=offset, count=count, cookie_name=cookie_name)

List the assistants the caller may read

Assistants the caller holds a grant on, with the caller's tier, ordered by
`sort` (newest first by default).

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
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
    api_instance = AssistantRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    id = [56] # List[Optional[int]] | Only these numeric ids. (optional)
    ownership = 'ownership_example' # str | mine: made by the caller and not installed from the marketplace; shared: everything else. (optional)
    tag_id = [56] # List[int] | Only assistants with any of these tags. (optional)
    hide_deleting = False # bool | Leave out assistants that are being deleted. (optional) (default to False)
    sort = 'sort_example' # str | recently_used: caller's latest chat, then last update; recently_created (default); recently_updated; name_asc; name_desc. (optional)
    limit = 200 # int | Page size, at most 200. (optional) (default to 200)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    count = False # bool | Return only {'count': n} for the same filters. (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the assistants the caller may read
        api_response = api_instance.v1_list_assistants(search=search, id=id, ownership=ownership, tag_id=tag_id, hide_deleting=hide_deleting, sort=sort, limit=limit, offset=offset, count=count, cookie_name=cookie_name)
        print("The response of AssistantRead->v1_list_assistants:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_list_assistants: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **id** | [**List[Optional[int]]**](int.md)| Only these numeric ids. | [optional] 
 **ownership** | **str**| mine: made by the caller and not installed from the marketplace; shared: everything else. | [optional] 
 **tag_id** | [**List[int]**](int.md)| Only assistants with any of these tags. | [optional] 
 **hide_deleting** | **bool**| Leave out assistants that are being deleted. | [optional] [default to False]
 **sort** | **str**| recently_used: caller&#39;s latest chat, then last update; recently_created (default); recently_updated; name_asc; name_desc. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 200]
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

# **v1_my_memberships**
> object v1_my_memberships(cookie_name=cookie_name)

The caller's own assistant memberships

The caller's memberships, group-reached agents included: how each was
granted, whether it is a tool, and the caller's tier.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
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
    api_instance = AssistantRead(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The caller's own assistant memberships
        api_response = api_instance.v1_my_memberships(cookie_name=cookie_name)
        print("The response of AssistantRead->v1_my_memberships:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_my_memberships: %s\n" % e)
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

# **v1_recently_used**
> object v1_recently_used(limit=limit, cookie_name=cookie_name)

Assistants the caller chatted with lately

The caller's own newest assistant chats, one row per assistant.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.assistant_read import AssistantRead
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
    api_instance = AssistantRead(api_client)
    limit = 10 # int | Page size, at most 200. (optional) (default to 10)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Assistants the caller chatted with lately
        api_response = api_instance.v1_recently_used(limit=limit, cookie_name=cookie_name)
        print("The response of AssistantRead->v1_recently_used:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AssistantRead->v1_recently_used: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Page size, at most 200. | [optional] [default to 10]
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

