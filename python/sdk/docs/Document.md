# neuland_hub_sdk.Document

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**documents_complete_upload**](Document.md#documents_complete_upload) | **POST** /documents/uploads/{write_id}/complete | Complete a direct upload
[**documents_copy_documents**](Document.md#documents_copy_documents) | **POST** /documents/copy | Copy documents
[**documents_delete_chat_document**](Document.md#documents_delete_chat_document) | **DELETE** /documents/{document_id} | Delete a document
[**documents_delete_documents**](Document.md#documents_delete_documents) | **DELETE** /documents | Delete documents in bulk
[**documents_document_usage**](Document.md#documents_document_usage) | **POST** /documents/usage | Document counts and storage bytes by dimension
[**documents_get_file**](Document.md#documents_get_file) | **GET** /documents/{document_id} | Download a document
[**documents_get_text**](Document.md#documents_get_text) | **GET** /documents/{document_id}/text | Get a document&#39;s extracted text
[**documents_import_documents**](Document.md#documents_import_documents) | **POST** /documents/import | Import documents from a connected source
[**documents_mint_upload_urls**](Document.md#documents_mint_upload_urls) | **POST** /documents/upload-urls | Mint direct upload URLs
[**documents_retry_document**](Document.md#documents_retry_document) | **POST** /documents/{document_id}/retry | Retry document processing
[**documents_unimport_documents**](Document.md#documents_unimport_documents) | **DELETE** /documents/import | Remove imported documents
[**documents_upload_documents**](Document.md#documents_upload_documents) | **POST** /documents | Upload documents


# **documents_complete_upload**
> UploadCompleteOut documents_complete_upload(write_id, cookie_name=cookie_name, upload_complete_data=upload_complete_data)

Complete a direct upload

Verify every declared blob landed, commit the write and start ingestion.

A 409 ``blobs_missing`` lists what to re-PUT; the session stays open for a
retry. With ``drop_missing`` the files still absent are forgotten instead and
the rest commits.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.upload_complete_data import UploadCompleteData
from neuland_hub_sdk.models.upload_complete_out import UploadCompleteOut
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
    api_instance = Document(api_client)
    write_id = 'write_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)
    upload_complete_data = neuland_hub_sdk.UploadCompleteData() # UploadCompleteData |  (optional)

    try:
        # Complete a direct upload
        api_response = api_instance.documents_complete_upload(write_id, cookie_name=cookie_name, upload_complete_data=upload_complete_data)
        print("The response of Document->documents_complete_upload:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_complete_upload: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **write_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 
 **upload_complete_data** | [**UploadCompleteData**](UploadCompleteData.md)|  | [optional] 

### Return type

[**UploadCompleteOut**](UploadCompleteOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**403** | Usage limit exceeded. |  -  |
**404** | No such upload session. |  -  |
**409** | Blobs are missing or short, or the session is already closed. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_copy_documents**
> DocumentCopyOut documents_copy_documents(document_copy_in, cookie_name=cookie_name)

Copy documents

Copy documents into one place, leaving the originals where they are. With no
target the copies are attachments for a new chat: send their ids with its first
message. A document that cannot be copied is left out and named in `skipped`.

In a chat the copies are ready at once. Elsewhere, on a Spaces tenant, their
bytes are copied in the background and ingested like an upload's.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.document_copy_in import DocumentCopyIn
from neuland_hub_sdk.models.document_copy_out import DocumentCopyOut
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
    api_instance = Document(api_client)
    document_copy_in = neuland_hub_sdk.DocumentCopyIn() # DocumentCopyIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Copy documents
        api_response = api_instance.documents_copy_documents(document_copy_in, cookie_name=cookie_name)
        print("The response of Document->documents_copy_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_copy_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_copy_in** | [**DocumentCopyIn**](DocumentCopyIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**DocumentCopyOut**](DocumentCopyOut.md)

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
**403** | Usage limit exceeded, caller lacks access to the target entity, or an API-key or Entra caller may not download chat audio while the tenant&#39;s downloads are off. |  -  |
**404** | The target project, chat, assistant, or library does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_delete_chat_document**
> documents_delete_chat_document(document_id, cookie_name=cookie_name)

Delete a document

Delete a document and its associated content.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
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
    api_instance = Document(api_client)
    document_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete a document
        api_instance.documents_delete_chat_document(document_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Document->documents_delete_chat_document: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **UUID**|  | 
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
**403** | Caller may not access this document. |  -  |
**404** | No document exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_delete_documents**
> BulkDeleteOut documents_delete_documents(bulk_delete_request, cookie_name=cookie_name)

Delete documents in bulk

Queue a bulk delete and return immediately.

Per-document access checks and row deletes run in the worker: inline they
cost several serial queries each, so a large selection held the request
open for minutes and a closed tab left the delete half done. The caller's
own permission is still checked here, per document access in the task.

Connector-managed documents are named back instead of queued: the task's
access check refuses them (``check_document_mutation_access`` answers 409),
and would otherwise skip them in silence, leaving rows the caller was told
had gone. One query, so the response stays constant-time.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.bulk_delete_out import BulkDeleteOut
from neuland_hub_sdk.models.bulk_delete_request import BulkDeleteRequest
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
    api_instance = Document(api_client)
    bulk_delete_request = neuland_hub_sdk.BulkDeleteRequest() # BulkDeleteRequest | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Delete documents in bulk
        api_response = api_instance.documents_delete_documents(bulk_delete_request, cookie_name=cookie_name)
        print("The response of Document->documents_delete_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_delete_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bulk_delete_request** | [**BulkDeleteRequest**](BulkDeleteRequest.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**BulkDeleteOut**](BulkDeleteOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Caller may not delete documents. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_document_usage**
> DocumentUsageResponse documents_document_usage(document_usage_request, cookie_name=cookie_name)

Document counts and storage bytes by dimension

Aggregate the tenant's document storage by dimension and time bucket.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.document_usage_request import DocumentUsageRequest
from neuland_hub_sdk.models.document_usage_response import DocumentUsageResponse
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
    api_instance = Document(api_client)
    document_usage_request = neuland_hub_sdk.DocumentUsageRequest() # DocumentUsageRequest | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Document counts and storage bytes by dimension
        api_response = api_instance.documents_document_usage(document_usage_request, cookie_name=cookie_name)
        print("The response of Document->documents_document_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_document_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_usage_request** | [**DocumentUsageRequest**](DocumentUsageRequest.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**DocumentUsageResponse**](DocumentUsageResponse.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | Too many group_by dimensions, or a truncated bucketed result. |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Admin privileges required, or user-level analytics is not enabled for the tenant. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_get_file**
> bytes documents_get_file(document_id, cookie_name=cookie_name)

Download a document

Stream a document's content as an attachment to authorized callers.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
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
    api_instance = Document(api_client)
    document_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Download a document
        api_response = api_instance.documents_get_file(document_id, cookie_name=cookie_name)
        print("The response of Document->documents_get_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_get_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **UUID**|  | 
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
**403** | Caller may not access this document, or an API-key or Entra caller may not download chat audio while the tenant&#39;s downloads are off. |  -  |
**404** | No document exists with the given id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_get_text**
> DocumentTextOut documents_get_text(document_id, cookie_name=cookie_name)

Get a document's extracted text

Return the text extracted from a document by the processing pipeline.

Type-agnostic: a PDF yields its extracted text, an audio/video upload yields
its transcript — both are stored in the same place by the same pipeline.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.document_text_out import DocumentTextOut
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
    api_instance = Document(api_client)
    document_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get a document's extracted text
        api_response = api_instance.documents_get_text(document_id, cookie_name=cookie_name)
        print("The response of Document->documents_get_text:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_get_text: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**DocumentTextOut**](DocumentTextOut.md)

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
**403** | Caller may not access this document. |  -  |
**404** | No such document, its text is not extracted yet, or it is in the knowledge corpus. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_import_documents**
> UUID documents_import_documents(src, drive_id, drive_item_ids, cookie_name=cookie_name, project_id=project_id, chat_id=chat_id, assistant_id=assistant_id, message_id=message_id, library_id=library_id)

Import documents from a connected source

Import drive items from a connected source as documents; returns an import token.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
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
    api_instance = Document(api_client)
    src = 'src_example' # str | Source type which the documents will be imported from
    drive_id = 'drive_id_example' # str | Drive ID
    drive_item_ids = ['drive_item_ids_example'] # List[str] | Item IDs of the documents to be imported
    cookie_name = 'cookie_name_example' # str |  (optional)
    project_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    assistant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    message_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)

    try:
        # Import documents from a connected source
        api_response = api_instance.documents_import_documents(src, drive_id, drive_item_ids, cookie_name=cookie_name, project_id=project_id, chat_id=chat_id, assistant_id=assistant_id, message_id=message_id, library_id=library_id)
        print("The response of Document->documents_import_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_import_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **src** | **str**| Source type which the documents will be imported from | 
 **drive_id** | **str**| Drive ID | 
 **drive_item_ids** | [**List[str]**](str.md)| Item IDs of the documents to be imported | 
 **cookie_name** | **str**|  | [optional] 
 **project_id** | **UUID**|  | [optional] 
 **chat_id** | **UUID**|  | [optional] 
 **assistant_id** | **UUID**|  | [optional] 
 **message_id** | **UUID**|  | [optional] 
 **library_id** | **UUID**|  | [optional] 

### Return type

**UUID**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**400** | The provided source type is not supported. |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Usage limit exceeded, caller lacks access to the target entity, the SharePoint site is not enabled for the tenant, or the caller lacks the Sync data sources permission. |  -  |
**404** | The referenced project, chat, assistant, or library does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_mint_upload_urls**
> UploadTargetsOut documents_mint_upload_urls(upload_targets_data, cookie_name=cookie_name)

Mint direct upload URLs

Declare up to 1000 files and get a short-lived PUT URL per file.

Bytes go straight from the browser to storage; every chunk of one upload
session (same ``session_id``) lands on one corpus write, which
``/documents/uploads/{write_id}/complete`` then verifies and commits.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.upload_targets_data import UploadTargetsData
from neuland_hub_sdk.models.upload_targets_out import UploadTargetsOut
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
    api_instance = Document(api_client)
    upload_targets_data = neuland_hub_sdk.UploadTargetsData() # UploadTargetsData | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Mint direct upload URLs
        api_response = api_instance.documents_mint_upload_urls(upload_targets_data, cookie_name=cookie_name)
        print("The response of Document->documents_mint_upload_urls:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_mint_upload_urls: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **upload_targets_data** | [**UploadTargetsData**](UploadTargetsData.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**UploadTargetsOut**](UploadTargetsOut.md)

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
**403** | Usage limit exceeded, or caller lacks access to the target entity. |  -  |
**404** | The referenced project, chat, assistant, or library does not exist. |  -  |
**409** | The upload session is closed, full, or storage cannot mint URLs. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_retry_document**
> documents_retry_document(document_id, cookie_name=cookie_name)

Retry document processing

Re-run processing for a previously failed document.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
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
    api_instance = Document(api_client)
    document_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Retry document processing
        api_instance.documents_retry_document(document_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Document->documents_retry_document: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **document_id** | **UUID**|  | 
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
**403** | Usage limit exceeded, or caller may not access this document. |  -  |
**404** | No document exists with the given id. |  -  |
**409** | The document is still processing, or its file was retried the maximum number of times. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_unimport_documents**
> documents_unimport_documents(src, drive_id, drive_item_ids, cookie_name=cookie_name, project_id=project_id, chat_id=chat_id, assistant_id=assistant_id, library_id=library_id)

Remove imported documents

Delete documents previously imported from a source for the given entity.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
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
    api_instance = Document(api_client)
    src = 'src_example' # str | Source type which the documents will be imported from
    drive_id = 'drive_id_example' # str | Sharepoint drive ID
    drive_item_ids = ['drive_item_ids_example'] # List[str] | Sharepoint item IDs of the documents to be unimported
    cookie_name = 'cookie_name_example' # str |  (optional)
    project_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    assistant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)

    try:
        # Remove imported documents
        api_instance.documents_unimport_documents(src, drive_id, drive_item_ids, cookie_name=cookie_name, project_id=project_id, chat_id=chat_id, assistant_id=assistant_id, library_id=library_id)
    except Exception as e:
        print("Exception when calling Document->documents_unimport_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **src** | **str**| Source type which the documents will be imported from | 
 **drive_id** | **str**| Sharepoint drive ID | 
 **drive_item_ids** | [**List[str]**](str.md)| Sharepoint item IDs of the documents to be unimported | 
 **cookie_name** | **str**|  | [optional] 
 **project_id** | **UUID**|  | [optional] 
 **chat_id** | **UUID**|  | [optional] 
 **assistant_id** | **UUID**|  | [optional] 
 **library_id** | **UUID**|  | [optional] 

### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Successful Response |  -  |
**400** | The provided source type is not supported. |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Caller lacks access to the target entity. |  -  |
**404** | The referenced project, chat, or assistant does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documents_upload_documents**
> List[Document] documents_upload_documents(files, cookie_name=cookie_name, project_id=project_id, chat_id=chat_id, assistant_id=assistant_id, message_id=message_id, library_id=library_id)

Upload documents

Upload files as documents and kick off async processing for the given entity.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document import Document
from neuland_hub_sdk.models.document import Document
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
    api_instance = Document(api_client)
    files = None # List[bytes] | 
    cookie_name = 'cookie_name_example' # str |  (optional)
    project_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    chat_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    assistant_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    message_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)
    library_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID |  (optional)

    try:
        # Upload documents
        api_response = api_instance.documents_upload_documents(files, cookie_name=cookie_name, project_id=project_id, chat_id=chat_id, assistant_id=assistant_id, message_id=message_id, library_id=library_id)
        print("The response of Document->documents_upload_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Document->documents_upload_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **files** | **List[bytes]**|  | 
 **cookie_name** | **str**|  | [optional] 
 **project_id** | **UUID**|  | [optional] 
 **chat_id** | **UUID**|  | [optional] 
 **assistant_id** | **UUID**|  | [optional] 
 **message_id** | **UUID**|  | [optional] 
 **library_id** | **UUID**|  | [optional] 

### Return type

[**List[Document]**](Document.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Usage limit exceeded, or caller lacks access to the target entity. |  -  |
**404** | The referenced project, chat, assistant, or library does not exist. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

