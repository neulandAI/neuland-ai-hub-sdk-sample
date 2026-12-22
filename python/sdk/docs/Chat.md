# neuland_hub_sdk.Chat

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**chatgroups_add_chat_to_group**](Chat.md#chatgroups_add_chat_to_group) | **PUT** /chat-groups/{group_id}/items/{chat_id} | Put a chat in a chat group
[**chatgroups_create_chat_group**](Chat.md#chatgroups_create_chat_group) | **POST** /chat-groups | Create a chat group
[**chatgroups_delete_chat_group**](Chat.md#chatgroups_delete_chat_group) | **DELETE** /chat-groups/{group_id} | Ungroup: delete a chat group and keep its chats
[**chatgroups_remove_chat_from_group**](Chat.md#chatgroups_remove_chat_from_group) | **DELETE** /chat-groups/{group_id}/items/{chat_id} | Take a chat out of a chat group
[**chatgroups_update_chat_group**](Chat.md#chatgroups_update_chat_group) | **PATCH** /chat-groups/{group_id} | Rename or recolour a chat group
[**chats_add_library_to_chat**](Chat.md#chats_add_library_to_chat) | **POST** /chats/{chat_id}/libraries/{library_id} | Add a library to a chat
[**chats_cancel_message**](Chat.md#chats_cancel_message) | **POST** /chats/{chat_id}/cancel | Cancel in-progress generation
[**chats_convert_chat**](Chat.md#chats_convert_chat) | **GET** /chats/{chat_id}/convert | Export a whole chat as a document
[**chats_deactivate_documents**](Chat.md#chats_deactivate_documents) | **POST** /chats/{chat_id}/inactive-documents | Deactivate documents in a chat
[**chats_exempt_chat_from_retention**](Chat.md#chats_exempt_chat_from_retention) | **PUT** /chats/{chat_id}/retention-exempt | Never delete a chat for inactivity
[**chats_list_chat_message_turns**](Chat.md#chats_list_chat_message_turns) | **GET** /chats/{chat_id}/turns | List message turns for a chat
[**chats_move_chat**](Chat.md#chats_move_chat) | **POST** /chats/{chat_id}/move | Move a chat into a project
[**chats_remove_chat**](Chat.md#chats_remove_chat) | **DELETE** /chats/{chat_id} | Delete a chat
[**chats_remove_inactive_documents**](Chat.md#chats_remove_inactive_documents) | **DELETE** /chats/{chat_id}/inactive-documents | Reactivate documents in a chat
[**chats_remove_library_from_chat**](Chat.md#chats_remove_library_from_chat) | **DELETE** /chats/{chat_id}/libraries/{library_id} | Remove a library from a chat
[**chats_set_chat_consult**](Chat.md#chats_set_chat_consult) | **POST** /chats/{chat_id}/consult | Turn consulting the caller&#39;s agents on or off for a chat
[**chats_set_chat_model**](Chat.md#chats_set_chat_model) | **POST** /chats/{chat_id}/model | Change the model of a chat
[**chats_summerize_chat**](Chat.md#chats_summerize_chat) | **GET** /chats/{chat_id}/summary | Summarize a chat
[**chats_unexempt_chat_from_retention**](Chat.md#chats_unexempt_chat_from_retention) | **DELETE** /chats/{chat_id}/retention-exempt | Let chat retention apply to a chat again
[**chats_update_chat**](Chat.md#chats_update_chat) | **PATCH** /chats/{chat_id} | Update a chat


# **chatgroups_add_chat_to_group**
> chatgroups_add_chat_to_group(group_id, chat_id, cookie_name=cookie_name)

Put a chat in a chat group

Put a chat the caller can read in one of their groups. A chat already in
another of their groups moves; other people's groups are untouched.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    group_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat group.
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Put a chat in a chat group
        api_instance.chatgroups_add_chat_to_group(group_id, chat_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chatgroups_add_chat_to_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **UUID**| Public id of the chat group. | 
 **chat_id** | **UUID**| Public id of the chat. | 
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
**401** | Missing or invalid authentication. |  -  |
**404** | The caller has no such group, or cannot read such a chat. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroups_create_chat_group**
> ChatGroup chatgroups_create_chat_group(chat_group_in, cookie_name=cookie_name)

Create a chat group

Create an empty group of the caller's.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat_group import ChatGroup
from neuland_hub_sdk.models.chat_group_in import ChatGroupIn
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
    api_instance = Chat(api_client)
    chat_group_in = neuland_hub_sdk.ChatGroupIn() # ChatGroupIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Create a chat group
        api_response = api_instance.chatgroups_create_chat_group(chat_group_in, cookie_name=cookie_name)
        print("The response of Chat->chatgroups_create_chat_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chatgroups_create_chat_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_group_in** | [**ChatGroupIn**](ChatGroupIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ChatGroup**](ChatGroup.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroups_delete_chat_group**
> chatgroups_delete_chat_group(group_id, cookie_name=cookie_name)

Ungroup: delete a chat group and keep its chats

Delete one of the caller's groups. Its chats stay, in no group.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    group_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat group.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Ungroup: delete a chat group and keep its chats
        api_instance.chatgroups_delete_chat_group(group_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chatgroups_delete_chat_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **UUID**| Public id of the chat group. | 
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
**401** | Missing or invalid authentication. |  -  |
**404** | The caller has no such group. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroups_remove_chat_from_group**
> chatgroups_remove_chat_from_group(group_id, chat_id, cookie_name=cookie_name)

Take a chat out of a chat group

Take a chat out of one of the caller's groups. Works without access to the
chat, and on one not in the group.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    group_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat group.
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Take a chat out of a chat group
        api_instance.chatgroups_remove_chat_from_group(group_id, chat_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chatgroups_remove_chat_from_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **UUID**| Public id of the chat group. | 
 **chat_id** | **UUID**| Public id of the chat. | 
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
**401** | Missing or invalid authentication. |  -  |
**404** | The caller has no such group. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroups_update_chat_group**
> ChatGroup chatgroups_update_chat_group(group_id, chat_group_update_in, cookie_name=cookie_name)

Rename or recolour a chat group

Change the name or colour of one of the caller's groups.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat_group import ChatGroup
from neuland_hub_sdk.models.chat_group_update_in import ChatGroupUpdateIn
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
    api_instance = Chat(api_client)
    group_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat group.
    chat_group_update_in = neuland_hub_sdk.ChatGroupUpdateIn() # ChatGroupUpdateIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Rename or recolour a chat group
        api_response = api_instance.chatgroups_update_chat_group(group_id, chat_group_update_in, cookie_name=cookie_name)
        print("The response of Chat->chatgroups_update_chat_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chatgroups_update_chat_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **UUID**| Public id of the chat group. | 
 **chat_group_update_in** | [**ChatGroupUpdateIn**](ChatGroupUpdateIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ChatGroup**](ChatGroup.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The caller has no such group. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_add_library_to_chat**
> ChatLibrary chats_add_library_to_chat(chat_id, library_id, cookie_name=cookie_name)

Add a library to a chat

Enables a library in a chat by creating a new association

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat_library import ChatLibrary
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the library to enable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Add a library to a chat
        api_response = api_instance.chats_add_library_to_chat(chat_id, library_id, cookie_name=cookie_name)
        print("The response of Chat->chats_add_library_to_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_add_library_to_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
 **library_id** | **UUID**| ID of the library to enable. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ChatLibrary**](ChatLibrary.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to the chat or the library. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_cancel_message**
> object chats_cancel_message(chat_id, cookie_name=cookie_name)

Cancel in-progress generation

Cancel any pending or streaming message generation in the chat.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Cancel in-progress generation
        api_response = api_instance.chats_cancel_message(chat_id, cookie_name=cookie_name)
        print("The response of Chat->chats_cancel_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_cancel_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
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
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat, or the running answer is another person&#39;s and the caller does not own the chat. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_convert_chat**
> bytes chats_convert_chat(chat_id, format=format, lang=lang, tz=tz, cookie_name=cookie_name)

Export a whole chat as a document

Every message of the chat, oldest first, in one document: the same
rendering as a single-message export, with the author and time of each.
A long chat is rendered in chunks and merged, so it has no size limit.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat.
    format = 'format_example' # str | Output format. (optional)
    lang = 'lang_example' # str | Language of the export's labels (`en`, `de`). Defaults to the caller's saved language, else `en`. (optional)
    tz = 'tz_example' # str | IANA timezone for the timestamps. Defaults to the caller's saved timezone, else UTC. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Export a whole chat as a document
        api_response = api_instance.chats_convert_chat(chat_id, format=format, lang=lang, tz=tz, cookie_name=cookie_name)
        print("The response of Chat->chats_convert_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_convert_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| Public id of the chat. | 
 **format** | **str**| Output format. | [optional] 
 **lang** | **str**| Language of the export&#39;s labels (&#x60;en&#x60;, &#x60;de&#x60;). Defaults to the caller&#39;s saved language, else &#x60;en&#x60;. | [optional] 
 **tz** | **str**| IANA timezone for the timestamps. Defaults to the caller&#39;s saved timezone, else UTC. | [optional] 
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
**200** | The chat transcript. |  -  |
**400** | The chat has no messages. |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | Chat does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_deactivate_documents**
> List[ChatInactiveDocumentOut] chats_deactivate_documents(chat_id, document_ids, cookie_name=cookie_name)

Deactivate documents in a chat

Exclude the given documents from the chat's retrieval context.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat_inactive_document_out import ChatInactiveDocumentOut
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    document_ids = None # List[UUID] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Deactivate documents in a chat
        api_response = api_instance.chats_deactivate_documents(chat_id, document_ids, cookie_name=cookie_name)
        print("The response of Chat->chats_deactivate_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_deactivate_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
 **document_ids** | [**List[UUID]**](UUID.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[ChatInactiveDocumentOut]**](ChatInactiveDocumentOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | Chat or one of the documents does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_exempt_chat_from_retention**
> chats_exempt_chat_from_retention(chat_id, cookie_name=cookie_name)

Never delete a chat for inactivity

Exempt the caller's own chat from the tenant's chat retention.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Never delete a chat for inactivity
        api_instance.chats_exempt_chat_from_retention(chat_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chats_exempt_chat_from_retention: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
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
**401** | Missing or invalid authentication. |  -  |
**403** | Not the chat&#39;s owner. |  -  |
**404** | No chat exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_list_chat_message_turns**
> List[MessageTurnOut] chats_list_chat_message_turns(chat_id, limit=limit, offset=offset, cookie_name=cookie_name)

List message turns for a chat

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.message_turn_out import MessageTurnOut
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat.
    limit = 50 # int | Max turns to return (newest first). (optional) (default to 50)
    offset = 0 # int | Number of newest turns to skip. (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List message turns for a chat
        api_response = api_instance.chats_list_chat_message_turns(chat_id, limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of Chat->chats_list_chat_message_turns:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_list_chat_message_turns: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| Public id of the chat. | 
 **limit** | **int**| Max turns to return (newest first). | [optional] [default to 50]
 **offset** | **int**| Number of newest turns to skip. | [optional] [default to 0]
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[MessageTurnOut]**](MessageTurnOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Turns, newest first. |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | Chat does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_move_chat**
> Chat chats_move_chat(chat_id, chat_move_in, cookie_name=cookie_name)

Move a chat into a project

Move a chat the caller owns into a project they are a member of (viewer,
editor or owner), from outside any project or from another project. It keeps
its messages, files, knowledge and the caller's pin, read and group state. It
lands private unless `private` is false; who can read it then follows from the
project and `private`, as for a chat started there, which a viewer may do too.

A shared project chat moves or turns private, and any chat moves in as shared,
only while no one but the caller has written in it, put a file in it or added a
library to it; an agent's reply belongs to the turn it answers and does not count
on its own. A private project chat moves only without others' project files.

On a hub with the corpus, a project chat with files cannot leave the project or
turn private either: the corpus indexes them in the project's knowledge, and
nothing moves them out yet.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat import Chat
from neuland_hub_sdk.models.chat_move_in import ChatMoveIn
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the chat to move.
    chat_move_in = neuland_hub_sdk.ChatMoveIn() # ChatMoveIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Move a chat into a project
        api_response = api_instance.chats_move_chat(chat_id, chat_move_in, cookie_name=cookie_name)
        print("The response of Chat->chats_move_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_move_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| Public id of the chat to move. | 
 **chat_move_in** | [**ChatMoveIn**](ChatMoveIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Chat**](Chat.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Not the chat&#39;s owner, or not a member of the project. |  -  |
**404** | No such chat or project. |  -  |
**422** | A turn is running or waits for an answer, or the chat cannot move: a playground or Office pane chat, a chat with messages, files or libraries from other people that would leave their shared project chat or reach a project&#39;s members, or a project chat with files in its project&#39;s knowledge on a hub with the corpus. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_remove_chat**
> chats_remove_chat(chat_id, cookie_name=cookie_name)

Delete a chat

Delete a chat and its messages.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat to delete.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a chat
        api_instance.chats_remove_chat(chat_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chats_remove_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat to delete. | 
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
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | No chat exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_remove_inactive_documents**
> BulkResult chats_remove_inactive_documents(chat_id, document_ids, cookie_name=cookie_name)

Reactivate documents in a chat

Re-include previously deactivated documents in the chat's retrieval context.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.bulk_result import BulkResult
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    document_ids = None # List[UUID] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Reactivate documents in a chat
        api_response = api_instance.chats_remove_inactive_documents(chat_id, document_ids, cookie_name=cookie_name)
        print("The response of Chat->chats_remove_inactive_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_remove_inactive_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
 **document_ids** | [**List[UUID]**](UUID.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**BulkResult**](BulkResult.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_remove_library_from_chat**
> chats_remove_library_from_chat(chat_id, library_id, cookie_name=cookie_name)

Remove a library from a chat

Disables a library from a chat by removing the association

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the library to disable.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Remove a library from a chat
        api_instance.chats_remove_library_from_chat(chat_id, library_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chats_remove_library_from_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
 **library_id** | **UUID**| ID of the library to disable. | 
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
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_set_chat_consult**
> Chat chats_set_chat_consult(chat_id, chat_consult_in, cookie_name=cookie_name)

Turn consulting the caller's agents on or off for a chat

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat import Chat
from neuland_hub_sdk.models.chat_consult_in import ChatConsultIn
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat to change.
    chat_consult_in = neuland_hub_sdk.ChatConsultIn() # ChatConsultIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Turn consulting the caller's agents on or off for a chat
        api_response = api_instance.chats_set_chat_consult(chat_id, chat_consult_in, cookie_name=cookie_name)
        print("The response of Chat->chats_set_chat_consult:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_set_chat_consult: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat to change. | 
 **chat_consult_in** | [**ChatConsultIn**](ChatConsultIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Chat**](Chat.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | No chat exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_set_chat_model**
> Chat chats_set_chat_model(chat_id, chat_model_in, cookie_name=cookie_name)

Change the model of a chat

The model change of `PATCH /chats/{chat_id}` alone, with its checks, for a
client that may not edit a chat otherwise: an Office pane's session reaches no
PATCH, so a copied token cannot rename a chat or change who sees it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat import Chat
from neuland_hub_sdk.models.chat_model_in import ChatModelIn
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat to change.
    chat_model_in = neuland_hub_sdk.ChatModelIn() # ChatModelIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Change the model of a chat
        api_response = api_instance.chats_set_chat_model(chat_id, chat_model_in, cookie_name=cookie_name)
        print("The response of Chat->chats_set_chat_model:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_set_chat_model: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat to change. | 
 **chat_model_in** | [**ChatModelIn**](ChatModelIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Chat**](Chat.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | No chat exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_summerize_chat**
> str chats_summerize_chat(chat_id, cookie_name=cookie_name)

Summarize a chat

Generate a short LLM summary of the chat's recent conversation.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat to summarize.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Summarize a chat
        api_response = api_instance.chats_summerize_chat(chat_id, cookie_name=cookie_name)
        print("The response of Chat->chats_summerize_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_summerize_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat to summarize. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**str**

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
**403** | No access to the chat, or usage budget exceeded. |  -  |
**404** | Chat or owning user does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_unexempt_chat_from_retention**
> chats_unexempt_chat_from_retention(chat_id, cookie_name=cookie_name)

Let chat retention apply to a chat again

Undo the exemption: the chat is deleted once idle past the period again.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Let chat retention apply to a chat again
        api_instance.chats_unexempt_chat_from_retention(chat_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Chat->chats_unexempt_chat_from_retention: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat. | 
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
**401** | Missing or invalid authentication. |  -  |
**403** | Not the chat&#39;s owner. |  -  |
**404** | No chat exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chats_update_chat**
> Chat chats_update_chat(chat_id, chat_in, cookie_name=cookie_name)

Update a chat

Update settings of an existing chat (name, model, temperature, etc.).

A shared project chat turning private takes its files with it, as a move does,
and is refused on the same grounds: messages, files or libraries from other
members, or files in the project's knowledge on a hub with the corpus. A private
project chat turning shared is refused while a turn waits on the user, or for
others' messages, files or libraries.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.chat import Chat
from neuland_hub_sdk.models.chat import Chat
from neuland_hub_sdk.models.chat_in import ChatIn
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
    api_instance = Chat(api_client)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | ID of the chat to update.
    chat_in = neuland_hub_sdk.ChatIn() # ChatIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Update a chat
        api_response = api_instance.chats_update_chat(chat_id, chat_in, cookie_name=cookie_name)
        print("The response of Chat->chats_update_chat:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Chat->chats_update_chat: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chat_id** | **UUID**| ID of the chat to update. | 
 **chat_in** | [**ChatIn**](ChatIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Chat**](Chat.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | No access to this chat. |  -  |
**404** | No chat exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

