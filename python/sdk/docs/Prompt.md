# neuland_hub_sdk.Prompt

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**promptfolders_create_folder**](Prompt.md#promptfolders_create_folder) | **POST** /prompt-folders | Create a prompt folder
[**promptfolders_delete_folder**](Prompt.md#promptfolders_delete_folder) | **DELETE** /prompt-folders/{folder_id} | Delete a prompt folder
[**promptfolders_file_item**](Prompt.md#promptfolders_file_item) | **PUT** /prompt-folders/{folder_id}/items/{item_id} | File a prompt in a prompt folder
[**promptfolders_unfile_item**](Prompt.md#promptfolders_unfile_item) | **DELETE** /prompt-folders/{folder_id}/items/{item_id} | Take a prompt out of a prompt folder
[**promptfolders_update_folder**](Prompt.md#promptfolders_update_folder) | **PATCH** /prompt-folders/{folder_id} | Rename a prompt folder or change who sees it
[**prompts_create_prompt**](Prompt.md#prompts_create_prompt) | **POST** /prompts/ | Create a prompt
[**prompts_delete_prompt**](Prompt.md#prompts_delete_prompt) | **DELETE** /prompts/{prompt_id} | Delete a prompt
[**prompts_optimize_prompt**](Prompt.md#prompts_optimize_prompt) | **POST** /prompts/optimize | Optimize a prompt
[**prompts_update_prompt**](Prompt.md#prompts_update_prompt) | **PATCH** /prompts/{prompt_id} | Update a prompt
[**prompts_update_prompt_groups**](Prompt.md#prompts_update_prompt_groups) | **PUT** /prompts/{prompt_id}/groups | Set prompt group access


# **promptfolders_create_folder**
> PromptFolder promptfolders_create_folder(folder_in, cookie_name=cookie_name)

Create a prompt folder

Create a folder owned by the caller in their tenant.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
from neuland_hub_sdk.models.folder_in import FolderIn
from neuland_hub_sdk.models.prompt_folder import PromptFolder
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
    api_instance = Prompt(api_client)
    folder_in = neuland_hub_sdk.FolderIn() # FolderIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Create a prompt folder
        api_response = api_instance.promptfolders_create_folder(folder_in, cookie_name=cookie_name)
        print("The response of Prompt->promptfolders_create_folder:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Prompt->promptfolders_create_folder: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **folder_in** | [**FolderIn**](FolderIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**PromptFolder**](PromptFolder.md)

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
**403** | Missing CREATE_PROMPTS, or CREATE_PUBLIC_PROMPTS for a public folder. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfolders_delete_folder**
> promptfolders_delete_folder(folder_id, cookie_name=cookie_name)

Delete a prompt folder

Delete a folder; its creator only. Its items stay, unfiled from it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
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
    api_instance = Prompt(api_client)
    folder_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt folder.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a prompt folder
        api_instance.promptfolders_delete_folder(folder_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Prompt->promptfolders_delete_folder: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **folder_id** | **UUID**| Public id of the prompt folder. | 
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
**403** | Not the folder&#39;s creator, or missing DELETE_PROMPTS. |  -  |
**404** | No prompt folder with this id the caller can see. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfolders_file_item**
> promptfolders_file_item(folder_id, item_id, cookie_name=cookie_name)

File a prompt in a prompt folder

File an item the caller can read in one of their own folders. It moves
the caller's earlier filing of the item, if any; colleagues' filings of it
stay where they are.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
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
    api_instance = Prompt(api_client)
    folder_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt folder.
    item_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt to file.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # File a prompt in a prompt folder
        api_instance.promptfolders_file_item(folder_id, item_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Prompt->promptfolders_file_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **folder_id** | **UUID**| Public id of the prompt folder. | 
 **item_id** | **UUID**| Public id of the prompt to file. | 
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
**403** | Not the folder&#39;s creator, or missing EDIT_PROMPTS. |  -  |
**404** | No prompt folder with this id the caller can see, or no prompt with this id the caller can read. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfolders_unfile_item**
> promptfolders_unfile_item(folder_id, item_id, cookie_name=cookie_name)

Take a prompt out of a prompt folder

Take an item out of one of the caller's folders. Works without access to
the item, and on one not in the folder.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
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
    api_instance = Prompt(api_client)
    folder_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt folder.
    item_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt to file.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Take a prompt out of a prompt folder
        api_instance.promptfolders_unfile_item(folder_id, item_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Prompt->promptfolders_unfile_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **folder_id** | **UUID**| Public id of the prompt folder. | 
 **item_id** | **UUID**| Public id of the prompt to file. | 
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
**403** | Not the folder&#39;s creator, or missing EDIT_PROMPTS. |  -  |
**404** | No prompt folder with this id the caller can see. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfolders_update_folder**
> PromptFolder promptfolders_update_folder(folder_id, folder_update_in, cookie_name=cookie_name)

Rename a prompt folder or change who sees it

Rename a folder or make it public or private; its creator only.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
from neuland_hub_sdk.models.folder_update_in import FolderUpdateIn
from neuland_hub_sdk.models.prompt_folder import PromptFolder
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
    api_instance = Prompt(api_client)
    folder_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt folder.
    folder_update_in = neuland_hub_sdk.FolderUpdateIn() # FolderUpdateIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Rename a prompt folder or change who sees it
        api_response = api_instance.promptfolders_update_folder(folder_id, folder_update_in, cookie_name=cookie_name)
        print("The response of Prompt->promptfolders_update_folder:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Prompt->promptfolders_update_folder: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **folder_id** | **UUID**| Public id of the prompt folder. | 
 **folder_update_in** | [**FolderUpdateIn**](FolderUpdateIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**PromptFolder**](PromptFolder.md)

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
**403** | Not the folder&#39;s creator, missing EDIT_PROMPTS, or missing CREATE_PUBLIC_PROMPTS to make it public. |  -  |
**404** | No prompt folder with this id the caller can see. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **prompts_create_prompt**
> Prompt prompts_create_prompt(prompt_in, cookie_name=cookie_name)

Create a prompt

Create a saved prompt for the current user.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
from neuland_hub_sdk.models.prompt import Prompt
from neuland_hub_sdk.models.prompt_in import PromptIn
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
    api_instance = Prompt(api_client)
    prompt_in = neuland_hub_sdk.PromptIn() # PromptIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Create a prompt
        api_response = api_instance.prompts_create_prompt(prompt_in, cookie_name=cookie_name)
        print("The response of Prompt->prompts_create_prompt:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Prompt->prompts_create_prompt: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **prompt_in** | [**PromptIn**](PromptIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Prompt**](Prompt.md)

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
**403** | Only admins may create public prompts. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **prompts_delete_prompt**
> prompts_delete_prompt(prompt_id, cookie_name=cookie_name)

Delete a prompt

Delete a prompt owned by the current user. Editors may not delete.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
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
    api_instance = Prompt(api_client)
    prompt_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt to delete.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a prompt
        api_instance.prompts_delete_prompt(prompt_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Prompt->prompts_delete_prompt: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **prompt_id** | **UUID**| Public id of the prompt to delete. | 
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
**403** | Not the owner of this prompt. |  -  |
**404** | No prompt exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **prompts_optimize_prompt**
> PromptOptimizeOut prompts_optimize_prompt(prompt_optimize_in, cookie_name=cookie_name)

Optimize a prompt

Rewrite a draft prompt into a clearer, better-structured version using an LLM.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
from neuland_hub_sdk.models.prompt_optimize_in import PromptOptimizeIn
from neuland_hub_sdk.models.prompt_optimize_out import PromptOptimizeOut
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
    api_instance = Prompt(api_client)
    prompt_optimize_in = neuland_hub_sdk.PromptOptimizeIn() # PromptOptimizeIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Optimize a prompt
        api_response = api_instance.prompts_optimize_prompt(prompt_optimize_in, cookie_name=cookie_name)
        print("The response of Prompt->prompts_optimize_prompt:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Prompt->prompts_optimize_prompt: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **prompt_optimize_in** | [**PromptOptimizeIn**](PromptOptimizeIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**PromptOptimizeOut**](PromptOptimizeOut.md)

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
**403** | Usage budget exceeded. |  -  |
**404** | Current user does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **prompts_update_prompt**
> Prompt prompts_update_prompt(prompt_id, prompt_in, cookie_name=cookie_name)

Update a prompt

Update a prompt the current user owns or has been given edit rights on.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
from neuland_hub_sdk.models.prompt import Prompt
from neuland_hub_sdk.models.prompt_in import PromptIn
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
    api_instance = Prompt(api_client)
    prompt_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt to update.
    prompt_in = neuland_hub_sdk.PromptIn() # PromptIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Update a prompt
        api_response = api_instance.prompts_update_prompt(prompt_id, prompt_in, cookie_name=cookie_name)
        print("The response of Prompt->prompts_update_prompt:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Prompt->prompts_update_prompt: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **prompt_id** | **UUID**| Public id of the prompt to update. | 
 **prompt_in** | [**PromptIn**](PromptIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Prompt**](Prompt.md)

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
**403** | Not an editor, or only admins may make a prompt public. |  -  |
**404** | No prompt exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **prompts_update_prompt_groups**
> List[PromptGroupOut] prompts_update_prompt_groups(prompt_id, prompt_groups_in, cookie_name=cookie_name)

Set prompt group access

Grant or update prompt access for user groups (replaces the current set).

A group is granted use of the prompt (`viewer`).

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.prompt import Prompt
from neuland_hub_sdk.models.prompt_group_out import PromptGroupOut
from neuland_hub_sdk.models.prompt_groups_in import PromptGroupsIn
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
    api_instance = Prompt(api_client)
    prompt_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the prompt.
    prompt_groups_in = neuland_hub_sdk.PromptGroupsIn() # PromptGroupsIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Set prompt group access
        api_response = api_instance.prompts_update_prompt_groups(prompt_id, prompt_groups_in, cookie_name=cookie_name)
        print("The response of Prompt->prompts_update_prompt_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Prompt->prompts_update_prompt_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **prompt_id** | **UUID**| Public id of the prompt. | 
 **prompt_groups_in** | [**PromptGroupsIn**](PromptGroupsIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[PromptGroupOut]**](PromptGroupOut.md)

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
**403** | Not the owner of this prompt. |  -  |
**404** | Prompt does not exist, or one or more groups not found. |  -  |
**409** | The prompt is public; public prompts cannot be shared with groups. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

