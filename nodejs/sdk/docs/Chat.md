# Chat

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**chatgroupsAddChatToGroup**](#chatgroupsaddchattogroup) | **PUT** /chat-groups/{group_id}/items/{chat_id} | Put a chat in a chat group|
|[**chatgroupsCreateChatGroup**](#chatgroupscreatechatgroup) | **POST** /chat-groups | Create a chat group|
|[**chatgroupsDeleteChatGroup**](#chatgroupsdeletechatgroup) | **DELETE** /chat-groups/{group_id} | Ungroup: delete a chat group and keep its chats|
|[**chatgroupsRemoveChatFromGroup**](#chatgroupsremovechatfromgroup) | **DELETE** /chat-groups/{group_id}/items/{chat_id} | Take a chat out of a chat group|
|[**chatgroupsUpdateChatGroup**](#chatgroupsupdatechatgroup) | **PATCH** /chat-groups/{group_id} | Rename or recolour a chat group|
|[**chatsAddLibraryToChat**](#chatsaddlibrarytochat) | **POST** /chats/{chat_id}/libraries/{library_id} | Add a library to a chat|
|[**chatsCancelMessage**](#chatscancelmessage) | **POST** /chats/{chat_id}/cancel | Cancel in-progress generation|
|[**chatsConvertChat**](#chatsconvertchat) | **GET** /chats/{chat_id}/convert | Export a whole chat as a document|
|[**chatsDeactivateDocuments**](#chatsdeactivatedocuments) | **POST** /chats/{chat_id}/inactive-documents | Deactivate documents in a chat|
|[**chatsExemptChatFromRetention**](#chatsexemptchatfromretention) | **PUT** /chats/{chat_id}/retention-exempt | Never delete a chat for inactivity|
|[**chatsListChatMessageTurns**](#chatslistchatmessageturns) | **GET** /chats/{chat_id}/turns | List message turns for a chat|
|[**chatsMoveChat**](#chatsmovechat) | **POST** /chats/{chat_id}/move | Move a chat into a project|
|[**chatsRemoveChat**](#chatsremovechat) | **DELETE** /chats/{chat_id} | Delete a chat|
|[**chatsRemoveInactiveDocuments**](#chatsremoveinactivedocuments) | **DELETE** /chats/{chat_id}/inactive-documents | Reactivate documents in a chat|
|[**chatsRemoveLibraryFromChat**](#chatsremovelibraryfromchat) | **DELETE** /chats/{chat_id}/libraries/{library_id} | Remove a library from a chat|
|[**chatsSetChatConsult**](#chatssetchatconsult) | **POST** /chats/{chat_id}/consult | Turn consulting the caller\&#39;s agents on or off for a chat|
|[**chatsSetChatModel**](#chatssetchatmodel) | **POST** /chats/{chat_id}/model | Change the model of a chat|
|[**chatsSummerizeChat**](#chatssummerizechat) | **GET** /chats/{chat_id}/summary | Summarize a chat|
|[**chatsUnexemptChatFromRetention**](#chatsunexemptchatfromretention) | **DELETE** /chats/{chat_id}/retention-exempt | Let chat retention apply to a chat again|
|[**chatsUpdateChat**](#chatsupdatechat) | **PATCH** /chats/{chat_id} | Update a chat|

# **chatgroupsAddChatToGroup**
> chatgroupsAddChatToGroup(requestParameters: ChatChatgroupsAddChatToGroupRequest)

Put a chat the caller can read in one of their groups. A chat already in another of their groups moves; other people\'s groups are untouched.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let groupId: string; //Public id of the chat group. (default to undefined)
let chatId: string; //Public id of the chat. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatgroupsAddChatToGroup({
    groupId,
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatgroupsAddChatToGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupId** | [**string**] | Public id of the chat group. | defaults to undefined|
| **chatId** | [**string**] | Public id of the chat. | defaults to undefined|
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
|**404** | The caller has no such group, or cannot read such a chat. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroupsCreateChatGroup**
> ChatGroup chatgroupsCreateChatGroup(requestParameters: ChatChatgroupsCreateChatGroupRequest)

Create an empty group of the caller\'s.

### Example

```typescript
import {
    Chat,
    Configuration,
    ChatGroupIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatGroupIn: ChatGroupIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatgroupsCreateChatGroup({
    chatGroupIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatgroupsCreateChatGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatGroupIn** | **ChatGroupIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ChatGroup**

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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroupsDeleteChatGroup**
> chatgroupsDeleteChatGroup(requestParameters: ChatChatgroupsDeleteChatGroupRequest)

Delete one of the caller\'s groups. Its chats stay, in no group.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let groupId: string; //Public id of the chat group. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatgroupsDeleteChatGroup({
    groupId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatgroupsDeleteChatGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupId** | [**string**] | Public id of the chat group. | defaults to undefined|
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
|**404** | The caller has no such group. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroupsRemoveChatFromGroup**
> chatgroupsRemoveChatFromGroup(requestParameters: ChatChatgroupsRemoveChatFromGroupRequest)

Take a chat out of one of the caller\'s groups. Works without access to the chat, and on one not in the group.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let groupId: string; //Public id of the chat group. (default to undefined)
let chatId: string; //Public id of the chat. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatgroupsRemoveChatFromGroup({
    groupId,
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatgroupsRemoveChatFromGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **groupId** | [**string**] | Public id of the chat group. | defaults to undefined|
| **chatId** | [**string**] | Public id of the chat. | defaults to undefined|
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
|**404** | The caller has no such group. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatgroupsUpdateChatGroup**
> ChatGroup chatgroupsUpdateChatGroup(requestParameters: ChatChatgroupsUpdateChatGroupRequest)

Change the name or colour of one of the caller\'s groups.

### Example

```typescript
import {
    Chat,
    Configuration,
    ChatGroupUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let groupId: string; //Public id of the chat group. (default to undefined)
let chatGroupUpdateIn: ChatGroupUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatgroupsUpdateChatGroup({
    groupId,
    chatGroupUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatgroupsUpdateChatGroupRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatGroupUpdateIn** | **ChatGroupUpdateIn**|  | |
| **groupId** | [**string**] | Public id of the chat group. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ChatGroup**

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
|**404** | The caller has no such group. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsAddLibraryToChat**
> ChatLibrary chatsAddLibraryToChat(requestParameters: ChatChatsAddLibraryToChatRequest)

Enables a library in a chat by creating a new association

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let libraryId: string; //ID of the library to enable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsAddLibraryToChat({
    chatId,
    libraryId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsAddLibraryToChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
| **libraryId** | [**string**] | ID of the library to enable. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ChatLibrary**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to the chat or the library. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsCancelMessage**
> any chatsCancelMessage(requestParameters: ChatChatsCancelMessageRequest)

Cancel any pending or streaming message generation in the chat.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsCancelMessage({
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsCancelMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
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
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to this chat, or the running answer is another person\&#39;s and the caller does not own the chat. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsConvertChat**
> File chatsConvertChat(requestParameters: ChatChatsConvertChatRequest)

Every message of the chat, oldest first, in one document: the same rendering as a single-message export, with the author and time of each. A long chat is rendered in chunks and merged, so it has no size limit.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //Public id of the chat. (default to undefined)
let format: 'pdf'; //Output format. (optional) (default to undefined)
let lang: string; //Language of the export\'s labels (`en`, `de`). Defaults to the caller\'s saved language, else `en`. (optional) (default to undefined)
let tz: string; //IANA timezone for the timestamps. Defaults to the caller\'s saved timezone, else UTC. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsConvertChat({
    chatId,
    format,
    lang,
    tz,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsConvertChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | Public id of the chat. | defaults to undefined|
| **format** | [**&#39;pdf&#39;**]**Array<&#39;pdf&#39;>** | Output format. | (optional) defaults to undefined|
| **lang** | [**string**] | Language of the export\&#39;s labels (&#x60;en&#x60;, &#x60;de&#x60;). Defaults to the caller\&#39;s saved language, else &#x60;en&#x60;. | (optional) defaults to undefined|
| **tz** | [**string**] | IANA timezone for the timestamps. Defaults to the caller\&#39;s saved timezone, else UTC. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**File**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | The chat transcript. |  -  |
|**400** | The chat has no messages. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to this chat. |  -  |
|**404** | Chat does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsDeactivateDocuments**
> Array<ChatInactiveDocumentOut> chatsDeactivateDocuments(requestParameters: ChatChatsDeactivateDocumentsRequest)

Exclude the given documents from the chat\'s retrieval context.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let documentIds: Array<string>; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsDeactivateDocuments({
    chatId,
    documentIds,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsDeactivateDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
| **documentIds** | **Array&lt;string&gt;** |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<ChatInactiveDocumentOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to this chat. |  -  |
|**404** | Chat or one of the documents does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsExemptChatFromRetention**
> chatsExemptChatFromRetention(requestParameters: ChatChatsExemptChatFromRetentionRequest)

Exempt the caller\'s own chat from the tenant\'s chat retention.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsExemptChatFromRetention({
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsExemptChatFromRetentionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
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
|**403** | Not the chat\&#39;s owner. |  -  |
|**404** | No chat exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsListChatMessageTurns**
> Array<MessageTurnOut> chatsListChatMessageTurns(requestParameters: ChatChatsListChatMessageTurnsRequest)


### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //Public id of the chat. (default to undefined)
let limit: number; //Max turns to return (newest first). (optional) (default to 50)
let offset: number; //Number of newest turns to skip. (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsListChatMessageTurns({
    chatId,
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsListChatMessageTurnsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | Public id of the chat. | defaults to undefined|
| **limit** | [**number**] | Max turns to return (newest first). | (optional) defaults to 50|
| **offset** | [**number**] | Number of newest turns to skip. | (optional) defaults to 0|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<MessageTurnOut>**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Turns, newest first. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to this chat. |  -  |
|**404** | Chat does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsMoveChat**
> Chat chatsMoveChat(requestParameters: ChatChatsMoveChatRequest)

Move a chat the caller owns into a project they are a member of (viewer, editor or owner), from outside any project or from another project. It keeps its messages, files, knowledge and the caller\'s pin, read and group state. It lands private unless `private` is false; who can read it then follows from the project and `private`, as for a chat started there, which a viewer may do too.  A shared project chat moves or turns private, and any chat moves in as shared, only while no one but the caller has written in it, put a file in it or added a library to it; an agent\'s reply belongs to the turn it answers and does not count on its own. A private project chat moves only without others\' project files.  On a hub with the corpus, a project chat with files cannot leave the project or turn private either: the corpus indexes them in the project\'s knowledge, and nothing moves them out yet.

### Example

```typescript
import {
    Chat,
    Configuration,
    ChatMoveIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //Public id of the chat to move. (default to undefined)
let chatMoveIn: ChatMoveIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsMoveChat({
    chatId,
    chatMoveIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsMoveChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatMoveIn** | **ChatMoveIn**|  | |
| **chatId** | [**string**] | Public id of the chat to move. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Chat**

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
|**403** | Not the chat\&#39;s owner, or not a member of the project. |  -  |
|**404** | No such chat or project. |  -  |
|**422** | A turn is running or waits for an answer, or the chat cannot move: a playground or Office pane chat, a chat with messages, files or libraries from other people that would leave their shared project chat or reach a project\&#39;s members, or a project chat with files in its project\&#39;s knowledge on a hub with the corpus. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsRemoveChat**
> chatsRemoveChat(requestParameters: ChatChatsRemoveChatRequest)

Delete a chat and its messages.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsRemoveChat({
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsRemoveChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat to delete. | defaults to undefined|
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
|**403** | No access to this chat. |  -  |
|**404** | No chat exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsRemoveInactiveDocuments**
> BulkResult chatsRemoveInactiveDocuments(requestParameters: ChatChatsRemoveInactiveDocumentsRequest)

Re-include previously deactivated documents in the chat\'s retrieval context.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let documentIds: Array<string>; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsRemoveInactiveDocuments({
    chatId,
    documentIds,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsRemoveInactiveDocumentsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
| **documentIds** | **Array&lt;string&gt;** |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**BulkResult**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to this chat. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsRemoveLibraryFromChat**
> chatsRemoveLibraryFromChat(requestParameters: ChatChatsRemoveLibraryFromChatRequest)

Disables a library from a chat by removing the association

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let libraryId: string; //ID of the library to disable. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsRemoveLibraryFromChat({
    chatId,
    libraryId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsRemoveLibraryFromChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
| **libraryId** | [**string**] | ID of the library to disable. | defaults to undefined|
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
|**403** | No access to this chat. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsSetChatConsult**
> Chat chatsSetChatConsult(requestParameters: ChatChatsSetChatConsultRequest)


### Example

```typescript
import {
    Chat,
    Configuration,
    ChatConsultIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat to change. (default to undefined)
let chatConsultIn: ChatConsultIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsSetChatConsult({
    chatId,
    chatConsultIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsSetChatConsultRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatConsultIn** | **ChatConsultIn**|  | |
| **chatId** | [**string**] | ID of the chat to change. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Chat**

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
|**403** | No access to this chat. |  -  |
|**404** | No chat exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsSetChatModel**
> Chat chatsSetChatModel(requestParameters: ChatChatsSetChatModelRequest)

The model change of `PATCH /chats/{chat_id}` alone, with its checks, for a client that may not edit a chat otherwise: an Office pane\'s session reaches no PATCH, so a copied token cannot rename a chat or change who sees it.

### Example

```typescript
import {
    Chat,
    Configuration,
    ChatModelIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat to change. (default to undefined)
let chatModelIn: ChatModelIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsSetChatModel({
    chatId,
    chatModelIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsSetChatModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatModelIn** | **ChatModelIn**|  | |
| **chatId** | [**string**] | ID of the chat to change. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Chat**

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
|**403** | No access to this chat. |  -  |
|**404** | No chat exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsSummerizeChat**
> string chatsSummerizeChat(requestParameters: ChatChatsSummerizeChatRequest)

Generate a short LLM summary of the chat\'s recent conversation.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat to summarize. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsSummerizeChat({
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsSummerizeChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat to summarize. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**string**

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
|**403** | No access to the chat, or usage budget exceeded. |  -  |
|**404** | Chat or owning user does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsUnexemptChatFromRetention**
> chatsUnexemptChatFromRetention(requestParameters: ChatChatsUnexemptChatFromRetentionRequest)

Undo the exemption: the chat is deleted once idle past the period again.

### Example

```typescript
import {
    Chat,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsUnexemptChatFromRetention({
    chatId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsUnexemptChatFromRetentionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatId** | [**string**] | ID of the chat. | defaults to undefined|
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
|**403** | Not the chat\&#39;s owner. |  -  |
|**404** | No chat exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **chatsUpdateChat**
> Chat chatsUpdateChat(requestParameters: ChatChatsUpdateChatRequest)

Update settings of an existing chat (name, model, temperature, etc.).  A shared project chat turning private takes its files with it, as a move does, and is refused on the same grounds: messages, files or libraries from other members, or files in the project\'s knowledge on a hub with the corpus. A private project chat turning shared is refused while a turn waits on the user, or for others\' messages, files or libraries.

### Example

```typescript
import {
    Chat,
    Configuration,
    ChatIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Chat(configuration);

let chatId: string; //ID of the chat to update. (default to undefined)
let chatIn: ChatIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.chatsUpdateChat({
    chatId,
    chatIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ChatChatsUpdateChatRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **chatIn** | **ChatIn**|  | |
| **chatId** | [**string**] | ID of the chat to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Chat**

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
|**403** | No access to this chat. |  -  |
|**404** | No chat exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

