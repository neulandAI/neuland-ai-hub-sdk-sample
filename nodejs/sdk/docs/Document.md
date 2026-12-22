# Document

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**documentsCompleteUpload**](#documentscompleteupload) | **POST** /documents/uploads/{write_id}/complete | Complete a direct upload|
|[**documentsCopyDocuments**](#documentscopydocuments) | **POST** /documents/copy | Copy documents|
|[**documentsDeleteChatDocument**](#documentsdeletechatdocument) | **DELETE** /documents/{document_id} | Delete a document|
|[**documentsDeleteDocuments**](#documentsdeletedocuments) | **DELETE** /documents | Delete documents in bulk|
|[**documentsDocumentUsage**](#documentsdocumentusage) | **POST** /documents/usage | Document counts and storage bytes by dimension|
|[**documentsGetFile**](#documentsgetfile) | **GET** /documents/{document_id} | Download a document|
|[**documentsGetText**](#documentsgettext) | **GET** /documents/{document_id}/text | Get a document\&#39;s extracted text|
|[**documentsImportDocuments**](#documentsimportdocuments) | **POST** /documents/import | Import documents from a connected source|
|[**documentsMintUploadUrls**](#documentsmintuploadurls) | **POST** /documents/upload-urls | Mint direct upload URLs|
|[**documentsRetryDocument**](#documentsretrydocument) | **POST** /documents/{document_id}/retry | Retry document processing|
|[**documentsUnimportDocuments**](#documentsunimportdocuments) | **DELETE** /documents/import | Remove imported documents|
|[**documentsUploadDocuments**](#documentsuploaddocuments) | **POST** /documents | Upload documents|

# **documentsCompleteUpload**
> UploadCompleteOut documentsCompleteUpload(requestParameters: DocumentDocumentsCompleteUploadRequest)

Verify every declared blob landed, commit the write and start ingestion.  A 409 ``blobs_missing`` lists what to re-PUT; the session stays open for a retry. With ``drop_missing`` the files still absent are forgotten instead and the rest commits.

### Example

```typescript
import {
    Document,
    Configuration,
    UploadCompleteData
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let writeId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let uploadCompleteData: UploadCompleteData; // (optional)

const { status, data } = await apiInstance.documentsCompleteUpload({
    writeId,
    cookieName,
    uploadCompleteData
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsCompleteUploadRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **uploadCompleteData** | **UploadCompleteData**|  | |
| **writeId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UploadCompleteOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**403** | Usage limit exceeded. |  -  |
|**404** | No such upload session. |  -  |
|**409** | Blobs are missing or short, or the session is already closed. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsCopyDocuments**
> DocumentCopyOut documentsCopyDocuments(requestParameters: DocumentDocumentsCopyDocumentsRequest)

Copy documents into one place, leaving the originals where they are. With no target the copies are attachments for a new chat: send their ids with its first message. A document that cannot be copied is left out and named in `skipped`.  In a chat the copies are ready at once. Elsewhere, on a Spaces tenant, their bytes are copied in the background and ingested like an upload\'s.

### Example

```typescript
import {
    Document,
    Configuration,
    DocumentCopyIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let documentCopyIn: DocumentCopyIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsCopyDocuments({
    documentCopyIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsCopyDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **documentCopyIn** | **DocumentCopyIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DocumentCopyOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Usage limit exceeded, caller lacks access to the target entity, or an API-key or Entra caller may not download chat audio while the tenant\&#39;s downloads are off. |  -  |
|**404** | The target project, chat, assistant, or library does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsDeleteChatDocument**
> documentsDeleteChatDocument(requestParameters: DocumentDocumentsDeleteChatDocumentRequest)

Delete a document and its associated content.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let documentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsDeleteChatDocument({
    documentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsDeleteChatDocumentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **documentId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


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
|**204** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller may not access this document. |  -  |
|**404** | No document exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsDeleteDocuments**
> BulkDeleteOut documentsDeleteDocuments(requestParameters: DocumentDocumentsDeleteDocumentsRequest)

Queue a bulk delete and return immediately.  Per-document access checks and row deletes run in the worker: inline they cost several serial queries each, so a large selection held the request open for minutes and a closed tab left the delete half done. The caller\'s own permission is still checked here, per document access in the task.  Connector-managed documents are named back instead of queued: the task\'s access check refuses them (``check_document_mutation_access`` answers 409), and would otherwise skip them in silence, leaving rows the caller was told had gone. One query, so the response stays constant-time.

### Example

```typescript
import {
    Document,
    Configuration,
    BulkDeleteRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let bulkDeleteRequest: BulkDeleteRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsDeleteDocuments({
    bulkDeleteRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsDeleteDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **bulkDeleteRequest** | **BulkDeleteRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**BulkDeleteOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**202** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller may not delete documents. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsDocumentUsage**
> DocumentUsageResponse documentsDocumentUsage(requestParameters: DocumentDocumentsDocumentUsageRequest)

Aggregate the tenant\'s document storage by dimension and time bucket.

### Example

```typescript
import {
    Document,
    Configuration,
    DocumentUsageRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let documentUsageRequest: DocumentUsageRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsDocumentUsage({
    documentUsageRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsDocumentUsageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **documentUsageRequest** | **DocumentUsageRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DocumentUsageResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Too many group_by dimensions, or a truncated bucketed result. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required, or user-level analytics is not enabled for the tenant. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsGetFile**
> any documentsGetFile(requestParameters: DocumentDocumentsGetFileRequest)

Stream a document\'s content as an attachment to authorized callers.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let documentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsGetFile({
    documentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsGetFileRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **documentId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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
|**403** | Caller may not access this document, or an API-key or Entra caller may not download chat audio while the tenant\&#39;s downloads are off. |  -  |
|**404** | No document exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsGetText**
> DocumentTextOut documentsGetText(requestParameters: DocumentDocumentsGetTextRequest)

Return the text extracted from a document by the processing pipeline.  Type-agnostic: a PDF yields its extracted text, an audio/video upload yields its transcript — both are stored in the same place by the same pipeline.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let documentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsGetText({
    documentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsGetTextRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **documentId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DocumentTextOut**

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
|**403** | Caller may not access this document. |  -  |
|**404** | No such document, its text is not extracted yet, or it is in the knowledge corpus. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsImportDocuments**
> string documentsImportDocuments(requestParameters: DocumentDocumentsImportDocumentsRequest)

Import drive items from a connected source as documents; returns an import token.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let src: string; //Source type which the documents will be imported from (default to undefined)
let driveId: string; //Drive ID (default to undefined)
let driveItemIds: Array<string>; //Item IDs of the documents to be imported (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let projectId: string; // (optional) (default to undefined)
let chatId: string; // (optional) (default to undefined)
let assistantId: string; // (optional) (default to undefined)
let messageId: string; // (optional) (default to undefined)
let libraryId: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsImportDocuments({
    src,
    driveId,
    driveItemIds,
    cookieName,
    projectId,
    chatId,
    assistantId,
    messageId,
    libraryId
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsImportDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **src** | [**string**] | Source type which the documents will be imported from | defaults to undefined|
| **driveId** | [**string**] | Drive ID | defaults to undefined|
| **driveItemIds** | **Array&lt;string&gt;** | Item IDs of the documents to be imported | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|
| **projectId** | [**string**] |  | (optional) defaults to undefined|
| **chatId** | [**string**] |  | (optional) defaults to undefined|
| **assistantId** | [**string**] |  | (optional) defaults to undefined|
| **messageId** | [**string**] |  | (optional) defaults to undefined|
| **libraryId** | [**string**] |  | (optional) defaults to undefined|


### Return type

**string**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**400** | The provided source type is not supported. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Usage limit exceeded, caller lacks access to the target entity, the SharePoint site is not enabled for the tenant, or the caller lacks the Sync data sources permission. |  -  |
|**404** | The referenced project, chat, assistant, or library does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsMintUploadUrls**
> UploadTargetsOut documentsMintUploadUrls(requestParameters: DocumentDocumentsMintUploadUrlsRequest)

Declare up to 1000 files and get a short-lived PUT URL per file.  Bytes go straight from the browser to storage; every chunk of one upload session (same ``session_id``) lands on one corpus write, which ``/documents/uploads/{write_id}/complete`` then verifies and commits.

### Example

```typescript
import {
    Document,
    Configuration,
    UploadTargetsData
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let uploadTargetsData: UploadTargetsData; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsMintUploadUrls({
    uploadTargetsData,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsMintUploadUrlsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **uploadTargetsData** | **UploadTargetsData**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UploadTargetsOut**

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
|**403** | Usage limit exceeded, or caller lacks access to the target entity. |  -  |
|**404** | The referenced project, chat, assistant, or library does not exist. |  -  |
|**409** | The upload session is closed, full, or storage cannot mint URLs. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsRetryDocument**
> documentsRetryDocument(requestParameters: DocumentDocumentsRetryDocumentRequest)

Re-run processing for a previously failed document.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let documentId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsRetryDocument({
    documentId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsRetryDocumentRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **documentId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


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
|**204** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Usage limit exceeded, or caller may not access this document. |  -  |
|**404** | No document exists with the given id. |  -  |
|**409** | The document is still processing, or its file was retried the maximum number of times. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsUnimportDocuments**
> documentsUnimportDocuments(requestParameters: DocumentDocumentsUnimportDocumentsRequest)

Delete documents previously imported from a source for the given entity.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let src: string; //Source type which the documents will be imported from (default to undefined)
let driveId: string; //Sharepoint drive ID (default to undefined)
let driveItemIds: Array<string>; //Sharepoint item IDs of the documents to be unimported (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let projectId: string; // (optional) (default to undefined)
let chatId: string; // (optional) (default to undefined)
let assistantId: string; // (optional) (default to undefined)
let libraryId: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsUnimportDocuments({
    src,
    driveId,
    driveItemIds,
    cookieName,
    projectId,
    chatId,
    assistantId,
    libraryId
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsUnimportDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **src** | [**string**] | Source type which the documents will be imported from | defaults to undefined|
| **driveId** | [**string**] | Sharepoint drive ID | defaults to undefined|
| **driveItemIds** | **Array&lt;string&gt;** | Sharepoint item IDs of the documents to be unimported | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|
| **projectId** | [**string**] |  | (optional) defaults to undefined|
| **chatId** | [**string**] |  | (optional) defaults to undefined|
| **assistantId** | [**string**] |  | (optional) defaults to undefined|
| **libraryId** | [**string**] |  | (optional) defaults to undefined|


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
|**204** | Successful Response |  -  |
|**400** | The provided source type is not supported. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Caller lacks access to the target entity. |  -  |
|**404** | The referenced project, chat, or assistant does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **documentsUploadDocuments**
> Array<Document> documentsUploadDocuments(requestParameters: DocumentDocumentsUploadDocumentsRequest)

Upload files as documents and kick off async processing for the given entity.

### Example

```typescript
import {
    Document,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Document(configuration);

let files: Array<File>; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let projectId: string; // (optional) (default to undefined)
let chatId: string; // (optional) (default to undefined)
let assistantId: string; // (optional) (default to undefined)
let messageId: string; // (optional) (default to undefined)
let libraryId: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.documentsUploadDocuments({
    files,
    cookieName,
    projectId,
    chatId,
    assistantId,
    messageId,
    libraryId
});
```

### Parameters

Pass these as properties of one request object (`DocumentDocumentsUploadDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **files** | **Array&lt;File&gt;** |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|
| **projectId** | [**string**] |  | (optional) defaults to undefined|
| **chatId** | [**string**] |  | (optional) defaults to undefined|
| **assistantId** | [**string**] |  | (optional) defaults to undefined|
| **messageId** | [**string**] |  | (optional) defaults to undefined|
| **libraryId** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<Document>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Usage limit exceeded, or caller lacks access to the target entity. |  -  |
|**404** | The referenced project, chat, assistant, or library does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

