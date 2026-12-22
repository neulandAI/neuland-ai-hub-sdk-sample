# Corpus

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListCollections**](#v1listcollections) | **GET** /v1/retrieval/collections | List the corpus collections the caller may read|
|[**v1Search**](#v1search) | **POST** /v1/retrieval/search | Search the corpus knowledge base for relevant chunks|

# **v1ListCollections**
> Array<CollectionRefOut> v1ListCollections(requestParameters: CorpusV1ListCollectionsRequest = {})

Name + id for every readable collection — what the chat mention picker offers, and the only place a user can discover a collection id.

### Example

```typescript
import {
    Corpus,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Corpus(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListCollections({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CorpusV1ListCollectionsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<CollectionRefOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | The role lacks VIEW_LIBRARIES. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1Search**
> ChunkSearchResponse v1Search(requestParameters: CorpusV1SearchRequest)

Return the chunks most relevant to ``query``.  Scoped to the collections the caller may read, so a caller with no readable collection gets an empty list — not an error, and never another user\'s chunks.

### Example

```typescript
import {
    Corpus,
    Configuration,
    ChunkSearchRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Corpus(configuration);

let chunkSearchRequest: ChunkSearchRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1Search({
    chunkSearchRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CorpusV1SearchRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chunkSearchRequest** | **ChunkSearchRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ChunkSearchResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Usage budget exceeded, or the role lacks VIEW_LIBRARIES. |  -  |
|**503** | The knowledge search service is unavailable. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

