# neuland_hub_sdk.DocumentRead

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_documents**](DocumentRead.md#v1_list_documents) | **GET** /v1/read/documents | List the documents the caller may read


# **v1_list_documents**
> object v1_list_documents(search=search, project_id=project_id, library_id=library_id, chat_id=chat_id, assistant_id=assistant_id, chatless=chatless, mine=mine, content_state=content_state, content_state_not=content_state_not, content_error_null=content_error_null, import_token=import_token, imported_only=imported_only, public_id=public_id, corpus_file_id=corpus_file_id, created_from=created_from, created_to=created_to, location=location, file_type=file_type, sort=sort, mode=mode, with_usages=with_usages, group=group, limit=limit, offset=offset, cookie_name=cookie_name)

List the documents the caller may read

Visible documents, newest first unless `sort` says otherwise, with their processing state; `mode` returns
a count, ids only, or counts per project, library or chat instead.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.document_read import DocumentRead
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
    api_instance = DocumentRead(api_client)
    search = 'search_example' # str | Case-insensitive name filter. (optional)
    project_id = 56 # int | Only this numeric project id. (optional)
    library_id = 56 # int | Only this numeric library id. (optional)
    chat_id = 56 # int | Only this numeric chat id. (optional)
    assistant_id = 56 # int | Only this numeric assistant id. (optional)
    chatless = False # bool | Only rows with no chat. (optional) (default to False)
    mine = False # bool | Only the caller's own uploads. (optional) (default to False)
    content_state = ['content_state_example'] # List[str] | Keep only these content states. (optional)
    content_state_not = ['content_state_not_example'] # List[str] | Drop these content states. (optional)
    content_error_null = False # bool | Only rows whose content has no error. (optional) (default to False)
    import_token = ['import_token_example'] # List[str] | Only rows from these imports. (optional)
    imported_only = False # bool | Only rows carrying an import token. (optional) (default to False)
    public_id = ['public_id_example'] # List[str] | Only these public ids. (optional)
    corpus_file_id = ['corpus_file_id_example'] # List[str] | Only the documents behind these nnext files. (optional)
    created_from = '2013-10-20T19:20:30+01:00' # datetime | Only rows created at or after this time. (optional)
    created_to = '2013-10-20T19:20:30+01:00' # datetime | Only rows created at or before this time. (optional)
    location = 'location_example' # str | Only documents in a knowledge base, project, agent or chat. (optional)
    file_type = 'file_type_example' # str | Only this kind of file, by its extension. (optional)
    sort = new # str | Newest first (default), oldest first or by file name. (optional) (default to new)
    mode = 'rows' # str | rows, count, ids (every match, unpaged) or group_counts. (optional) (default to 'rows')
    with_usages = False # bool | Embed each row's chat usages (`usages`). (optional) (default to False)
    group = 'group_example' # str | The column mode=group_counts counts by. (optional)
    limit = 50 # int | Page size, at most 200. (optional) (default to 50)
    offset = 0 # int | Rows to skip. (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the documents the caller may read
        api_response = api_instance.v1_list_documents(search=search, project_id=project_id, library_id=library_id, chat_id=chat_id, assistant_id=assistant_id, chatless=chatless, mine=mine, content_state=content_state, content_state_not=content_state_not, content_error_null=content_error_null, import_token=import_token, imported_only=imported_only, public_id=public_id, corpus_file_id=corpus_file_id, created_from=created_from, created_to=created_to, location=location, file_type=file_type, sort=sort, mode=mode, with_usages=with_usages, group=group, limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of DocumentRead->v1_list_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DocumentRead->v1_list_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Case-insensitive name filter. | [optional] 
 **project_id** | **int**| Only this numeric project id. | [optional] 
 **library_id** | **int**| Only this numeric library id. | [optional] 
 **chat_id** | **int**| Only this numeric chat id. | [optional] 
 **assistant_id** | **int**| Only this numeric assistant id. | [optional] 
 **chatless** | **bool**| Only rows with no chat. | [optional] [default to False]
 **mine** | **bool**| Only the caller&#39;s own uploads. | [optional] [default to False]
 **content_state** | [**List[str]**](str.md)| Keep only these content states. | [optional] 
 **content_state_not** | [**List[str]**](str.md)| Drop these content states. | [optional] 
 **content_error_null** | **bool**| Only rows whose content has no error. | [optional] [default to False]
 **import_token** | [**List[str]**](str.md)| Only rows from these imports. | [optional] 
 **imported_only** | **bool**| Only rows carrying an import token. | [optional] [default to False]
 **public_id** | [**List[str]**](str.md)| Only these public ids. | [optional] 
 **corpus_file_id** | [**List[str]**](str.md)| Only the documents behind these nnext files. | [optional] 
 **created_from** | **datetime**| Only rows created at or after this time. | [optional] 
 **created_to** | **datetime**| Only rows created at or before this time. | [optional] 
 **location** | **str**| Only documents in a knowledge base, project, agent or chat. | [optional] 
 **file_type** | **str**| Only this kind of file, by its extension. | [optional] 
 **sort** | **str**| Newest first (default), oldest first or by file name. | [optional] [default to new]
 **mode** | **str**| rows, count, ids (every match, unpaged) or group_counts. | [optional] [default to &#39;rows&#39;]
 **with_usages** | **bool**| Embed each row&#39;s chat usages (&#x60;usages&#x60;). | [optional] [default to False]
 **group** | **str**| The column mode&#x3D;group_counts counts by. | [optional] 
 **limit** | **int**| Page size, at most 200. | [optional] [default to 50]
 **offset** | **int**| Rows to skip. | [optional] [default to 0]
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

