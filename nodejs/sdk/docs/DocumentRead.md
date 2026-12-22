# DocumentRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListDocuments**](#v1listdocuments) | **GET** /v1/read/documents | List the documents the caller may read|

# **v1ListDocuments**
> any v1ListDocuments(requestParameters: DocumentReadV1ListDocumentsRequest = {})

Visible documents, newest first unless `sort` says otherwise, with their processing state; `mode` returns a count, ids only, or counts per project, library or chat instead.

### Example

```typescript
import {
    DocumentRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new DocumentRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let projectId: number; //Only this numeric project id. (optional) (default to undefined)
let libraryId: number; //Only this numeric library id. (optional) (default to undefined)
let chatId: number; //Only this numeric chat id. (optional) (default to undefined)
let assistantId: number; //Only this numeric assistant id. (optional) (default to undefined)
let chatless: boolean; //Only rows with no chat. (optional) (default to false)
let mine: boolean; //Only the caller\'s own uploads. (optional) (default to false)
let contentState: Array<string>; //Keep only these content states. (optional) (default to undefined)
let contentStateNot: Array<string>; //Drop these content states. (optional) (default to undefined)
let contentErrorNull: boolean; //Only rows whose content has no error. (optional) (default to false)
let importToken: Array<string>; //Only rows from these imports. (optional) (default to undefined)
let importedOnly: boolean; //Only rows carrying an import token. (optional) (default to false)
let publicId: Array<string>; //Only these public ids. (optional) (default to undefined)
let corpusFileId: Array<string>; //Only the documents behind these nnext files. (optional) (default to undefined)
let createdFrom: string; //Only rows created at or after this time. (optional) (default to undefined)
let createdTo: string; //Only rows created at or before this time. (optional) (default to undefined)
let location: 'kb' | 'project' | 'agent' | 'chat'; //Only documents in a knowledge base, project, agent or chat. (optional) (default to undefined)
let fileType: 'pdf' | 'doc' | 'xls' | 'csv'; //Only this kind of file, by its extension. (optional) (default to undefined)
let sort: 'new' | 'old' | 'name'; //Newest first (default), oldest first or by file name. (optional) (default to 'new')
let mode: string; //rows, count, ids (every match, unpaged) or group_counts. (optional) (default to 'rows')
let withUsages: boolean; //Embed each row\'s chat usages (`usages`). (optional) (default to false)
let group: string; //The column mode=group_counts counts by. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 50)
let offset: number; //Rows to skip. (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListDocuments({
    search,
    projectId,
    libraryId,
    chatId,
    assistantId,
    chatless,
    mine,
    contentState,
    contentStateNot,
    contentErrorNull,
    importToken,
    importedOnly,
    publicId,
    corpusFileId,
    createdFrom,
    createdTo,
    location,
    fileType,
    sort,
    mode,
    withUsages,
    group,
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`DocumentReadV1ListDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **projectId** | [**number**] | Only this numeric project id. | (optional) defaults to undefined|
| **libraryId** | [**number**] | Only this numeric library id. | (optional) defaults to undefined|
| **chatId** | [**number**] | Only this numeric chat id. | (optional) defaults to undefined|
| **assistantId** | [**number**] | Only this numeric assistant id. | (optional) defaults to undefined|
| **chatless** | [**boolean**] | Only rows with no chat. | (optional) defaults to false|
| **mine** | [**boolean**] | Only the caller\&#39;s own uploads. | (optional) defaults to false|
| **contentState** | **Array&lt;string&gt;** | Keep only these content states. | (optional) defaults to undefined|
| **contentStateNot** | **Array&lt;string&gt;** | Drop these content states. | (optional) defaults to undefined|
| **contentErrorNull** | [**boolean**] | Only rows whose content has no error. | (optional) defaults to false|
| **importToken** | **Array&lt;string&gt;** | Only rows from these imports. | (optional) defaults to undefined|
| **importedOnly** | [**boolean**] | Only rows carrying an import token. | (optional) defaults to false|
| **publicId** | **Array&lt;string&gt;** | Only these public ids. | (optional) defaults to undefined|
| **corpusFileId** | **Array&lt;string&gt;** | Only the documents behind these nnext files. | (optional) defaults to undefined|
| **createdFrom** | [**string**] | Only rows created at or after this time. | (optional) defaults to undefined|
| **createdTo** | [**string**] | Only rows created at or before this time. | (optional) defaults to undefined|
| **location** | [**&#39;kb&#39; | &#39;project&#39; | &#39;agent&#39; | &#39;chat&#39;**]**Array<&#39;kb&#39; &#124; &#39;project&#39; &#124; &#39;agent&#39; &#124; &#39;chat&#39;>** | Only documents in a knowledge base, project, agent or chat. | (optional) defaults to undefined|
| **fileType** | [**&#39;pdf&#39; | &#39;doc&#39; | &#39;xls&#39; | &#39;csv&#39;**]**Array<&#39;pdf&#39; &#124; &#39;doc&#39; &#124; &#39;xls&#39; &#124; &#39;csv&#39;>** | Only this kind of file, by its extension. | (optional) defaults to undefined|
| **sort** | [**&#39;new&#39; | &#39;old&#39; | &#39;name&#39;**]**Array<&#39;new&#39; &#124; &#39;old&#39; &#124; &#39;name&#39;>** | Newest first (default), oldest first or by file name. | (optional) defaults to 'new'|
| **mode** | [**string**] | rows, count, ids (every match, unpaged) or group_counts. | (optional) defaults to 'rows'|
| **withUsages** | [**boolean**] | Embed each row\&#39;s chat usages (&#x60;usages&#x60;). | (optional) defaults to false|
| **group** | [**string**] | The column mode&#x3D;group_counts counts by. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 50|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

