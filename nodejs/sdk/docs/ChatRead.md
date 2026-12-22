# ChatRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1GetChat**](#v1getchat) | **GET** /v1/read/chats/{public_id} | One chat, if the caller may read it|
|[**v1GetChatById**](#v1getchatbyid) | **GET** /v1/read/chats/by-id/{chat_id} | Resolve a chat by its numeric id|
|[**v1ListChats**](#v1listchats) | **GET** /v1/read/chats | List the chats the caller may read|
|[**v1ListInactiveDocuments**](#v1listinactivedocuments) | **GET** /v1/read/chats/{public_id}/inactive-documents | Documents marked inactive in this chat|
|[**v1ListMessages**](#v1listmessages) | **GET** /v1/read/chats/{public_id}/messages | The chat transcript, incrementally|

# **v1GetChat**
> any v1GetChat(requestParameters: ChatReadV1GetChatRequest)

The chat with its project and assistant ids and the caller\'s tier.

### Example

```typescript
import {
    ChatRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ChatRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetChat({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatReadV1GetChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1GetChatById**
> any v1GetChatById(requestParameters: ChatReadV1GetChatByIdRequest)

The chat with the caller\'s tier, looked up by its numeric id.

### Example

```typescript
import {
    ChatRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ChatRead(configuration);

let chatId: number; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetChatById({
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatReadV1GetChatByIdRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**number**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ListChats**
> any v1ListChats(requestParameters: ChatReadV1ListChatsRequest = {})

Visible chats, newest first, each with its project/assistant public id and the caller\'s tier.  Each row\'s status for the sidebar: `needs_input` while its turn waits on the user (an approval or a question), generating while `busy` and not `needs_input`.

### Example

```typescript
import {
    ChatRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ChatRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let project: string; //Only this project\'s chats. (optional) (default to undefined)
let assistant: string; //Only this assistant\'s chats. (optional) (default to undefined)
let hasProject: boolean; //True: only chats in a project; false: only chats outside. (optional) (default to undefined)
let hasAssistant: boolean; //True: only chats with an assistant; false: only without. (optional) (default to undefined)
let hasOfficeApp: boolean; //True: only chats an Office pane started; false: only chats started anywhere else. (optional) (default to undefined)
let id: Array<number>; //Only these numeric ids. (optional) (default to undefined)
let individual: boolean; //True: chats with neither project nor assistant; false: with either. (optional) (default to undefined)
let createdFrom: string; //Only chats created at or after this time. (optional) (default to undefined)
let createdTo: string; //Only chats created at or before this time. (optional) (default to undefined)
let order: string; //Column to sort by, newest first. (optional) (default to 'created_at')
let limit: number; //Page size, at most 200. (optional) (default to 50)
let offset: number; //Rows to skip. (optional) (default to 0)
let count: boolean; //Return only {\'count\': n} for the same filters. (optional) (default to false)
let withCount: boolean; //Also send the total for these filters in X-Total-Count. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListChats({
    search,
    project,
    assistant,
    hasProject,
    hasAssistant,
    hasOfficeApp,
    id,
    individual,
    createdFrom,
    createdTo,
    order,
    limit,
    offset,
    count,
    withCount,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatReadV1ListChatsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **project** | [**string**] | Only this project\&#39;s chats. | (optional) defaults to undefined|
| **assistant** | [**string**] | Only this assistant\&#39;s chats. | (optional) defaults to undefined|
| **hasProject** | [**boolean**] | True: only chats in a project; false: only chats outside. | (optional) defaults to undefined|
| **hasAssistant** | [**boolean**] | True: only chats with an assistant; false: only without. | (optional) defaults to undefined|
| **hasOfficeApp** | [**boolean**] | True: only chats an Office pane started; false: only chats started anywhere else. | (optional) defaults to undefined|
| **id** | **Array&lt;number&gt;** | Only these numeric ids. | (optional) defaults to undefined|
| **individual** | [**boolean**] | True: chats with neither project nor assistant; false: with either. | (optional) defaults to undefined|
| **createdFrom** | [**string**] | Only chats created at or after this time. | (optional) defaults to undefined|
| **createdTo** | [**string**] | Only chats created at or before this time. | (optional) defaults to undefined|
| **order** | [**string**] | Column to sort by, newest first. | (optional) defaults to 'created_at'|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 50|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
| **count** | [**boolean**] | Return only {\&#39;count\&#39;: n} for the same filters. | (optional) defaults to false|
| **withCount** | [**boolean**] | Also send the total for these filters in X-Total-Count. | (optional) defaults to false|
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

# **v1ListInactiveDocuments**
> any v1ListInactiveDocuments(requestParameters: ChatReadV1ListInactiveDocumentsRequest)

Ids of the documents switched off in this chat, which its answers leave out.

### Example

```typescript
import {
    ChatRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ChatRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListInactiveDocuments({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatReadV1ListInactiveDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ListMessages**
> any v1ListMessages(requestParameters: ChatReadV1ListMessagesRequest)

Newest messages first, with their tool calls, files and documents; `since_id` polls for newer messages and `before_id` scrolls back.

### Example

```typescript
import {
    ChatRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new ChatRead(configuration);

let publicId: string; // (default to undefined)
let sinceId: number; //Only messages with id >= this, ascending. (optional) (default to undefined)
let beforeId: number; //Only messages with id < this, descending. (optional) (default to undefined)
let limit: number; //Page size, at most 100; not used with since_id. (optional) (default to 5)
let withFailedToolCalls: boolean; //Also embed FAILED tool calls and their files. (optional) (default to false)
let embeds: boolean; //False returns only each message\'s state columns: id, public_id, chat_id, state, state_reason, interrupt, updated_at. (optional) (default to true)
let fingerprint: string; //With since_id: the last answer\'s fingerprint header, or empty for none; an unchanged page then answers an empty list. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListMessages({
    publicId,
    sinceId,
    beforeId,
    limit,
    withFailedToolCalls,
    embeds,
    fingerprint,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatReadV1ListMessagesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
| **sinceId** | [**number**] | Only messages with id &gt;&#x3D; this, ascending. | (optional) defaults to undefined|
| **beforeId** | [**number**] | Only messages with id &lt; this, descending. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 100; not used with since_id. | (optional) defaults to 5|
| **withFailedToolCalls** | [**boolean**] | Also embed FAILED tool calls and their files. | (optional) defaults to false|
| **embeds** | [**boolean**] | False returns only each message\&#39;s state columns: id, public_id, chat_id, state, state_reason, interrupt, updated_at. | (optional) defaults to true|
| **fingerprint** | [**string**] | With since_id: the last answer\&#39;s fingerprint header, or empty for none; an unchanged page then answers an empty list. | (optional) defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

