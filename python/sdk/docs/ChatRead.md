# neuland_hub_sdk.ChatRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_get_chat**](ChatRead.md#v1_get_chat) | **GET** /v1/read/chats/{public_id} | One chat, if the caller may read it
[**v1_get_chat_by_id**](ChatRead.md#v1_get_chat_by_id) | **GET** /v1/read/chats/by-id/{chat_id} | Resolve a chat by its numeric id
[**v1_list_chats**](ChatRead.md#v1_list_chats) | **GET** /v1/read/chats | List the chats the caller may read
[**v1_list_inactive_documents**](ChatRead.md#v1_list_inactive_documents) | **GET** /v1/read/chats/{public_id}/inactive-documents | Documents marked inactive in this chat
[**v1_list_messages**](ChatRead.md#v1_list_messages) | **GET** /v1/read/chats/{public_id}/messages | The chat transcript, incrementally


# **v1_get_chat**
> object v1_get_chat(public_id, cookie_name=cookie_name)

One chat, if the caller may read it

The chat with its project and assistant ids and the caller's tier.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat_read import ChatRead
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
    api_instance = ChatRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One chat, if the caller may read it
        api_response = api_instance.v1_get_chat(public_id, cookie_name=cookie_name)
        print("The response of ChatRead->v1_get_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatRead->v1_get_chat: %s\n" % e)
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

# **v1_get_chat_by_id**
> object v1_get_chat_by_id(chat_id, cookie_name=cookie_name)

Resolve a chat by its numeric id

The chat with the caller's tier, looked up by its numeric id.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat_read import ChatRead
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
    api_instance = ChatRead(api_client)
    chat_id = 56 # int | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Resolve a chat by its numeric id
        api_response = api_instance.v1_get_chat_by_id(chat_id, cookie_name=cookie_name)
        print("The response of ChatRead->v1_get_chat_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatRead->v1_get_chat_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **int**|  | 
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

# **v1_list_chats**
> object v1_list_chats(search=search, project=project, assistant=assistant, has_project=has_project, has_assistant=has_assistant, has_office_app=has_office_app, id=id, individual=individual, created_from=created_from, created_to=created_to, order=order, limit=limit, offset=offset, count=count, with_count=with_count, cookie_name=cookie_name)

List the chats the caller may read

Visible chats, newest first, each with its project/assistant public id
and the caller's tier.

Each row's status for the sidebar: `needs_input` while its turn waits on the
user (an approval or a question), generating while `busy` and not
`needs_input`.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat_read import ChatRead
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
    api_instance = ChatRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    project = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Only this project's chats. (optional)
    assistant = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Only this assistant's chats. (optional)
    has_project = True # bool | True: only chats in a project; false: only chats outside. (optional)
    has_assistant = True # bool | True: only chats with an assistant; false: only without. (optional)
    has_office_app = True # bool | True: only chats an Office pane started; false: only chats started anywhere else. (optional)
    id = [56] # List[int] | Only these numeric ids. (optional)
    individual = True # bool | True: chats with neither project nor assistant; false: with either. (optional)
    created_from = '2013-10-20T19:20:30+01:00' # datetime | Only chats created at or after this time. (optional)
    created_to = '2013-10-20T19:20:30+01:00' # datetime | Only chats created at or before this time. (optional)
    order = 'created_at' # str | Column to sort by, newest first. (optional) (default to 'created_at')
    limit = 50 # int | Page size, at most 200. (optional) (default to 50)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    count = False # bool | Return only {'count': n} for the same filters. (optional) (default to False)
    with_count = False # bool | Also send the total for these filters in X-Total-Count. (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the chats the caller may read
        api_response = api_instance.v1_list_chats(search=search, project=project, assistant=assistant, has_project=has_project, has_assistant=has_assistant, has_office_app=has_office_app, id=id, individual=individual, created_from=created_from, created_to=created_to, order=order, limit=limit, offset=offset, count=count, with_count=with_count, cookie_name=cookie_name)
        print("The response of ChatRead->v1_list_chats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatRead->v1_list_chats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **project** | **UUID**| Only this project&#39;s chats. | [optional] 
 **assistant** | **UUID**| Only this assistant&#39;s chats. | [optional] 
 **has_project** | **bool**| True: only chats in a project; false: only chats outside. | [optional] 
 **has_assistant** | **bool**| True: only chats with an assistant; false: only without. | [optional] 
 **has_office_app** | **bool**| True: only chats an Office pane started; false: only chats started anywhere else. | [optional] 
 **id** | [**List[int]**](int.md)| Only these numeric ids. | [optional] 
 **individual** | **bool**| True: chats with neither project nor assistant; false: with either. | [optional] 
 **created_from** | **datetime**| Only chats created at or after this time. | [optional] 
 **created_to** | **datetime**| Only chats created at or before this time. | [optional] 
 **order** | **str**| Column to sort by, newest first. | [optional] [default to &#39;created_at&#39;]
 **limit** | **int**| Page size, at most 200. | [optional] [default to 50]
 **offset** | **int**| Rows to skip. | [optional] [default to 0]
 **count** | **bool**| Return only {&#39;count&#39;: n} for the same filters. | [optional] [default to False]
 **with_count** | **bool**| Also send the total for these filters in X-Total-Count. | [optional] [default to False]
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

# **v1_list_inactive_documents**
> object v1_list_inactive_documents(public_id, cookie_name=cookie_name)

Documents marked inactive in this chat

Ids of the documents switched off in this chat, which its answers leave out.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat_read import ChatRead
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
    api_instance = ChatRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Documents marked inactive in this chat
        api_response = api_instance.v1_list_inactive_documents(public_id, cookie_name=cookie_name)
        print("The response of ChatRead->v1_list_inactive_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatRead->v1_list_inactive_documents: %s\n" % e)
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

# **v1_list_messages**
> object v1_list_messages(public_id, since_id=since_id, before_id=before_id, limit=limit, with_failed_tool_calls=with_failed_tool_calls, embeds=embeds, fingerprint=fingerprint, cookie_name=cookie_name)

The chat transcript, incrementally

Newest messages first, with their tool calls, files and documents; `since_id`
polls for newer messages and `before_id` scrolls back.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat_read import ChatRead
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
    api_instance = ChatRead(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    since_id = 56 # int | Only messages with id >= this, ascending. (optional)
    before_id = 56 # int | Only messages with id < this, descending. (optional)
    limit = 5 # int | Page size, at most 100; not used with since_id. (optional) (default to 5)
    with_failed_tool_calls = False # bool | Also embed FAILED tool calls and their files. (optional) (default to False)
    embeds = True # bool | False returns only each message's state columns: id, public_id, chat_id, state, state_reason, interrupt, updated_at. (optional) (default to True)
    fingerprint = 'fingerprint_example' # str | With since_id: the last answer's fingerprint header, or empty for none; an unchanged page then answers an empty list. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The chat transcript, incrementally
        api_response = api_instance.v1_list_messages(public_id, since_id=since_id, before_id=before_id, limit=limit, with_failed_tool_calls=with_failed_tool_calls, embeds=embeds, fingerprint=fingerprint, cookie_name=cookie_name)
        print("The response of ChatRead->v1_list_messages:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ChatRead->v1_list_messages: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_id** | **UUID**|  | 
 **since_id** | **int**| Only messages with id &gt;&#x3D; this, ascending. | [optional] 
 **before_id** | **int**| Only messages with id &lt; this, descending. | [optional] 
 **limit** | **int**| Page size, at most 100; not used with since_id. | [optional] [default to 5]
 **with_failed_tool_calls** | **bool**| Also embed FAILED tool calls and their files. | [optional] [default to False]
 **embeds** | **bool**| False returns only each message&#39;s state columns: id, public_id, chat_id, state, state_reason, interrupt, updated_at. | [optional] [default to True]
 **fingerprint** | **str**| With since_id: the last answer&#39;s fingerprint header, or empty for none; an unchanged page then answers an empty list. | [optional] 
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

