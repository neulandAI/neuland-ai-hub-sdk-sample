# neuland_hub_sdk.Corpus

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_collections**](Corpus.md#v1_list_collections) | **GET** /v1/retrieval/collections | List the corpus collections the caller may read
[**v1_search**](Corpus.md#v1_search) | **POST** /v1/retrieval/search | Search the corpus knowledge base for relevant chunks


# **v1_list_collections**
> List[CollectionRefOut] v1_list_collections(cookie_name=cookie_name)

List the corpus collections the caller may read

Name + id for every readable collection — what the chat mention picker
offers, and the only place a user can discover a collection id.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.corpus import Corpus
from neuland_hub_sdk.models.collection_ref_out import CollectionRefOut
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
    api_instance = Corpus(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the corpus collections the caller may read
        api_response = api_instance.v1_list_collections(cookie_name=cookie_name)
        print("The response of Corpus->v1_list_collections:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Corpus->v1_list_collections: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[CollectionRefOut]**](CollectionRefOut.md)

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
**403** | The role lacks VIEW_LIBRARIES. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_search**
> ChunkSearchResponse v1_search(chunk_search_request, cookie_name=cookie_name)

Search the corpus knowledge base for relevant chunks

Return the chunks most relevant to ``query``.

Scoped to the collections the caller may read, so a caller with no readable
collection gets an empty list — not an error, and never another user's
chunks.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.corpus import Corpus
from neuland_hub_sdk.models.chunk_search_request import ChunkSearchRequest
from neuland_hub_sdk.models.chunk_search_response import ChunkSearchResponse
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
    api_instance = Corpus(api_client)
    chunk_search_request = neuland_hub_sdk.ChunkSearchRequest() # ChunkSearchRequest | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Search the corpus knowledge base for relevant chunks
        api_response = api_instance.v1_search(chunk_search_request, cookie_name=cookie_name)
        print("The response of Corpus->v1_search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Corpus->v1_search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chunk_search_request** | [**ChunkSearchRequest**](ChunkSearchRequest.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**ChunkSearchResponse**](ChunkSearchResponse.md)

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
**403** | Usage budget exceeded, or the role lacks VIEW_LIBRARIES. |  -  |
**503** | The knowledge search service is unavailable. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

