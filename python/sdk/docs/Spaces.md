# neuland_hub_sdk.Spaces

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_archive_selected_space_files**](Spaces.md#v1_archive_selected_space_files) | **POST** /v1/spaces/{space_id}/files/archive-selection | Download an archive of selected workspace paths
[**v1_archive_space_file**](Spaces.md#v1_archive_space_file) | **GET** /v1/spaces/{space_id}/files/archive | Download a workspace folder as a zip
[**v1_convert_space_file**](Spaces.md#v1_convert_space_file) | **POST** /v1/spaces/{space_id}/files/convert | Render a workspace page or Markdown file to PDF
[**v1_create_space_file_comment**](Spaces.md#v1_create_space_file_comment) | **POST** /v1/spaces/{space_id}/file-comments | Start a comment thread on a passage, or reply to one
[**v1_delete_space_file**](Spaces.md#v1_delete_space_file) | **DELETE** /v1/spaces/{space_id}/files | Delete a workspace file
[**v1_delete_space_file_comment**](Spaces.md#v1_delete_space_file_comment) | **DELETE** /v1/spaces/{space_id}/file-comments/{comment_id} | Delete a comment you wrote
[**v1_download_space_file**](Spaces.md#v1_download_space_file) | **GET** /v1/spaces/{space_id}/files/raw | Download a workspace file
[**v1_edit_space_file_comment**](Spaces.md#v1_edit_space_file_comment) | **PATCH** /v1/spaces/{space_id}/file-comments/{comment_id} | Rewrite a comment you wrote, or resolve or reopen a thread by its root
[**v1_list_space_file_comments**](Spaces.md#v1_list_space_file_comments) | **GET** /v1/spaces/{space_id}/file-comments | List a file&#39;s comment threads
[**v1_list_space_file_versions**](Spaces.md#v1_list_space_file_versions) | **GET** /v1/spaces/{space_id}/files/history | List the versions kept of a workspace file
[**v1_list_space_files**](Spaces.md#v1_list_space_files) | **GET** /v1/spaces/{space_id}/files | List a space&#39;s workspace files
[**v1_move_space_file**](Spaces.md#v1_move_space_file) | **POST** /v1/spaces/{space_id}/files/move | Move or rename a workspace file
[**v1_preview_space_file**](Spaces.md#v1_preview_space_file) | **GET** /v1/spaces/{space_id}/files/preview | Preview a workspace file
[**v1_restore_space_file**](Spaces.md#v1_restore_space_file) | **POST** /v1/spaces/{space_id}/files/restore | Restore a version of a workspace file
[**v1_upload_workspace_file**](Spaces.md#v1_upload_workspace_file) | **POST** /v1/spaces/{space_id}/attachments | Upload a file into the workspace


# **v1_archive_selected_space_files**
> bytes v1_archive_selected_space_files(space_id, archive_selection_body, cookie_name=cookie_name)

Download an archive of selected workspace paths

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
from neuland_hub_sdk.models.archive_selection_body import ArchiveSelectionBody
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    archive_selection_body = neuland_hub_sdk.ArchiveSelectionBody() # ArchiveSelectionBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Download an archive of selected workspace paths
        api_response = api_instance.v1_archive_selected_space_files(space_id, archive_selection_body, cookie_name=cookie_name)
        print("The response of Spaces->v1_archive_selected_space_files:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_archive_selected_space_files: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **archive_selection_body** | [**ArchiveSelectionBody**](ArchiveSelectionBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**bytes**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_archive_space_file**
> bytes v1_archive_space_file(space_id, path, cookie_name=cookie_name)

Download a workspace folder as a zip

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    path = 'path_example' # str | Workspace-relative folder path
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Download a workspace folder as a zip
        api_response = api_instance.v1_archive_space_file(space_id, path, cookie_name=cookie_name)
        print("The response of Spaces->v1_archive_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_archive_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **path** | **str**| Workspace-relative folder path | 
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
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_convert_space_file**
> bytes v1_convert_space_file(space_id, convert_body, cookie_name=cookie_name)

Render a workspace page or Markdown file to PDF

The PDF behind "Download as PDF" for an HTML page or a Markdown file, rendered
in the space's own sandbox: a page from its path, Markdown from its text. An office
file's PDF is its preview. nnext refuses a caller who may not write to the space.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
from neuland_hub_sdk.models.convert_body import ConvertBody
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    convert_body = neuland_hub_sdk.ConvertBody() # ConvertBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Render a workspace page or Markdown file to PDF
        api_response = api_instance.v1_convert_space_file(space_id, convert_body, cookie_name=cookie_name)
        print("The response of Spaces->v1_convert_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_convert_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **convert_body** | [**ConvertBody**](ConvertBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**bytes**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_create_space_file_comment**
> Dict[str, object] v1_create_space_file_comment(space_id, request_body, cookie_name=cookie_name)

Start a comment thread on a passage, or reply to one

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    request_body = None # Dict[str, object] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Start a comment thread on a passage, or reply to one
        api_response = api_instance.v1_create_space_file_comment(space_id, request_body, cookie_name=cookie_name)
        print("The response of Spaces->v1_create_space_file_comment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_create_space_file_comment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **request_body** | [**Dict[str, object]**](object.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_delete_space_file**
> Dict[str, object] v1_delete_space_file(space_id, path, cookie_name=cookie_name)

Delete a workspace file

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    path = 'path_example' # str | Workspace-relative file path
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a workspace file
        api_response = api_instance.v1_delete_space_file(space_id, path, cookie_name=cookie_name)
        print("The response of Spaces->v1_delete_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_delete_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **path** | **str**| Workspace-relative file path | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_delete_space_file_comment**
> Dict[str, object] v1_delete_space_file_comment(space_id, comment_id, cookie_name=cookie_name)

Delete a comment you wrote

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    comment_id = 'comment_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a comment you wrote
        api_response = api_instance.v1_delete_space_file_comment(space_id, comment_id, cookie_name=cookie_name)
        print("The response of Spaces->v1_delete_space_file_comment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_delete_space_file_comment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **comment_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_download_space_file**
> bytes v1_download_space_file(space_id, path, version=version, cookie_name=cookie_name)

Download a workspace file

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    path = 'path_example' # str | Workspace-relative file path
    version = 'version_example' # str | A version from the file's history, instead of the file now (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Download a workspace file
        api_response = api_instance.v1_download_space_file(space_id, path, version=version, cookie_name=cookie_name)
        print("The response of Spaces->v1_download_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_download_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **path** | **str**| Workspace-relative file path | 
 **version** | **str**| A version from the file&#39;s history, instead of the file now | [optional] 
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
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_edit_space_file_comment**
> Dict[str, object] v1_edit_space_file_comment(space_id, comment_id, request_body, cookie_name=cookie_name)

Rewrite a comment you wrote, or resolve or reopen a thread by its root

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    comment_id = 'comment_id_example' # str | 
    request_body = None # Dict[str, object] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Rewrite a comment you wrote, or resolve or reopen a thread by its root
        api_response = api_instance.v1_edit_space_file_comment(space_id, comment_id, request_body, cookie_name=cookie_name)
        print("The response of Spaces->v1_edit_space_file_comment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_edit_space_file_comment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **comment_id** | **str**|  | 
 **request_body** | [**Dict[str, object]**](object.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_list_space_file_comments**
> Dict[str, object] v1_list_space_file_comments(space_id, path, cookie_name=cookie_name)

List a file's comment threads

Roots and replies together, oldest first, plus `can_write`.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    path = 'path_example' # str | Workspace-relative file path
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List a file's comment threads
        api_response = api_instance.v1_list_space_file_comments(space_id, path, cookie_name=cookie_name)
        print("The response of Spaces->v1_list_space_file_comments:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_list_space_file_comments: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **path** | **str**| Workspace-relative file path | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_list_space_file_versions**
> List[Dict[str, object]] v1_list_space_file_versions(space_id, path, cookie_name=cookie_name)

List the versions kept of a workspace file

Newest first, as nnext keeps them: `id`, `size`, `at` (epoch seconds), `reason`
and `who` (`{kind: person, id}`, the id a Hub user's; `{kind: agent, turn}`; or
`{kind: files, source}`). `/files/raw` and `/files/preview` read one by its id.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    path = 'path_example' # str | Workspace-relative file path
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the versions kept of a workspace file
        api_response = api_instance.v1_list_space_file_versions(space_id, path, cookie_name=cookie_name)
        print("The response of Spaces->v1_list_space_file_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_list_space_file_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **path** | **str**| Workspace-relative file path | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**List[Dict[str, object]]**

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

# **v1_list_space_files**
> List[Dict[str, object]] v1_list_space_files(space_id, cookie_name=cookie_name)

List a space's workspace files

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List a space's workspace files
        api_response = api_instance.v1_list_space_files(space_id, cookie_name=cookie_name)
        print("The response of Spaces->v1_list_space_files:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_list_space_files: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**List[Dict[str, object]]**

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

# **v1_move_space_file**
> Dict[str, object] v1_move_space_file(space_id, move_body, cookie_name=cookie_name)

Move or rename a workspace file

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
from neuland_hub_sdk.models.move_body import MoveBody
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    move_body = neuland_hub_sdk.MoveBody() # MoveBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Move or rename a workspace file
        api_response = api_instance.v1_move_space_file(space_id, move_body, cookie_name=cookie_name)
        print("The response of Spaces->v1_move_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_move_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **move_body** | [**MoveBody**](MoveBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_preview_space_file**
> bytes v1_preview_space_file(space_id, path, version=version, cookie_name=cookie_name)

Preview a workspace file

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    path = 'path_example' # str | Workspace-relative file path
    version = 'version_example' # str | A version from the file's history, instead of the file now (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Preview a workspace file
        api_response = api_instance.v1_preview_space_file(space_id, path, version=version, cookie_name=cookie_name)
        print("The response of Spaces->v1_preview_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_preview_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **path** | **str**| Workspace-relative file path | 
 **version** | **str**| A version from the file&#39;s history, instead of the file now | [optional] 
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
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_restore_space_file**
> Dict[str, object] v1_restore_space_file(space_id, restore_body, cookie_name=cookie_name)

Restore a version of a workspace file

nnext keeps the file as it is now first, so a restore can be undone by another.
It writes the file like an upload does, but adds nothing a plan counts, so a used-up
budget does not refuse it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
from neuland_hub_sdk.models.restore_body import RestoreBody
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    restore_body = neuland_hub_sdk.RestoreBody() # RestoreBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Restore a version of a workspace file
        api_response = api_instance.v1_restore_space_file(space_id, restore_body, cookie_name=cookie_name)
        print("The response of Spaces->v1_restore_space_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_restore_space_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **restore_body** | [**RestoreBody**](RestoreBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_upload_workspace_file**
> Dict[str, object] v1_upload_workspace_file(space_id, file, cookie_name=cookie_name, staged=staged, on_conflict=on_conflict)

Upload a file into the workspace

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.spaces import Spaces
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
    api_instance = Spaces(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    file = None # bytes | 
    cookie_name = 'cookie_name_example' # str |  (optional)
    staged = False # bool |  (optional) (default to False)
    on_conflict = replace # str | What a file already at the name gets: `replace` writes over it; `fail` is 409 with nothing written. (optional) (default to replace)

    try:
        # Upload a file into the workspace
        api_response = api_instance.v1_upload_workspace_file(space_id, file, cookie_name=cookie_name, staged=staged, on_conflict=on_conflict)
        print("The response of Spaces->v1_upload_workspace_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Spaces->v1_upload_workspace_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **file** | **bytes**|  | 
 **cookie_name** | **str**|  | [optional] 
 **staged** | **bool**|  | [optional] [default to False]
 **on_conflict** | **str**| What a file already at the name gets: &#x60;replace&#x60; writes over it; &#x60;fail&#x60; is 409 with nothing written. | [optional] [default to replace]

### Return type

**Dict[str, object]**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

