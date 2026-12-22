# Message

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**messagesAnswerSharedQuestion**](#messagesanswersharedquestion) | **PUT** /messages/{message_id}/hil/answers/{index} | Answer one question of a pause shared by everyone in the chat|
|[**messagesContinueMessage**](#messagescontinuemessage) | **POST** /messages/{message_id}/continue | Continue a truncated assistant message|
|[**messagesConvertMessage**](#messagesconvertmessage) | **GET** /messages/{message_id}/convert | Convert a message to a document|
|[**messagesCreateMessage**](#messagescreatemessage) | **POST** /messages/ | Create a message|
|[**messagesGetMessage**](#messagesgetmessage) | **GET** /messages/{message_id} | Get a message|
|[**messagesGetMessageTurn**](#messagesgetmessageturn) | **GET** /messages/{message_id}/turn | Get all step-messages for a turn|
|[**messagesRephraseMessage**](#messagesrephrasemessage) | **GET** /messages/{message_id}/rephrase | Rephrase a message|
|[**messagesResumeMessage**](#messagesresumemessage) | **POST** /messages/{message_id}/hil | Resume a turn awaiting approval or user input|
|[**messagesSubmitMessage**](#messagessubmitmessage) | **POST** /messages/submit | Submit a message with attachments|
|[**messagesTranslateMessage**](#messagestranslatemessage) | **GET** /messages/{message_id}/translate | Translate a message|

# **messagesAnswerSharedQuestion**
> any messagesAnswerSharedQuestion(requestParameters: MessageMessagesAnswerSharedQuestionRequest)

Anyone who may write in the chat answers one question; everyone sees the answer and who gave it, and the answer to the last open question resumes the turn.

### Example

```typescript
import {
    Message,
    Configuration,
    SharedAnswerIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //Public id of the paused assistant reply. (default to undefined)
let index: number; //The question, in `interrupt.action_requests` order. (default to undefined)
let sharedAnswerIn: SharedAnswerIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesAnswerSharedQuestion({
    messageId,
    index,
    sharedAnswerIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesAnswerSharedQuestionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **sharedAnswerIn** | **SharedAnswerIn**|  | |
| **messageId** | [**string**] | Public id of the paused assistant reply. | defaults to undefined|
| **index** | [**number**] | The question, in &#x60;interrupt.action_requests&#x60; order. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**403** | No access to the chat, or only read access to it. |  -  |
|**404** | Message or its chat does not exist. |  -  |
|**409** | The question was answered or replaced in the meantime. |  -  |
|**422** | No such question, or the answer does not fit it. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesContinueMessage**
> MessageSubmitOut messagesContinueMessage(requestParameters: MessageMessagesContinueMessageRequest)

Resume an assistant reply that was cut off by the output-token limit.  Reprocesses the same assistant message: the model receives the chat history ending on the truncated reply plus a continuation instruction, and the new tokens are appended to the existing content under the same message id (no extra transcript entries). Only the newest message of a chat is continuable, and only when it completed with `state_reason=MAX_OUTPUT_TOKENS`.

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //Public id of the truncated assistant message. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesContinueMessage({
    messageId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesContinueMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageId** | [**string**] | Public id of the truncated assistant message. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MessageSubmitOut**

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
|**404** | Message does not exist. |  -  |
|**409** | Message is not continuable (wrong role/state/reason, or not the latest message of the chat). |  -  |
|**422** | The chat is busy with another generation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesConvertMessage**
> File messagesConvertMessage(requestParameters: MessageMessagesConvertMessageRequest)

Convert a message to various document formats.

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //ID of the message to convert. (default to undefined)
let format: 'pdf' | 'docx' | 'html' | 'rtf' | 'odt' | 'xlsx' | 'csv'; //Output format (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesConvertMessage({
    messageId,
    format,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesConvertMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageId** | [**string**] | ID of the message to convert. | defaults to undefined|
| **format** | [**&#39;pdf&#39; | &#39;docx&#39; | &#39;html&#39; | &#39;rtf&#39; | &#39;odt&#39; | &#39;xlsx&#39; | &#39;csv&#39;**]**Array<&#39;pdf&#39; &#124; &#39;docx&#39; &#124; &#39;html&#39; &#124; &#39;rtf&#39; &#124; &#39;odt&#39; &#124; &#39;xlsx&#39; &#124; &#39;csv&#39;>** | Output format | defaults to undefined|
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
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to the message\&#39;s chat. |  -  |
|**404** | Message or its chat does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesCreateMessage**
> MessageSubmitOut messagesCreateMessage(requestParameters: MessageMessagesCreateMessageRequest)

Send a JSON message to a chat (or start a new one) and enqueue generation.

### Example

```typescript
import {
    Message,
    Configuration,
    MessageIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageIn: MessageIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesCreateMessage({
    messageIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesCreateMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageIn** | **MessageIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MessageSubmitOut**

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
|**403** | No access to the chat/project/assistant, or usage budget exceeded. |  -  |
|**404** | Referenced chat or assistant does not exist. |  -  |
|**409** | The chat\&#39;s agent was deleted. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesGetMessage**
> MessageDetailOut messagesGetMessage(requestParameters: MessageMessagesGetMessageRequest)

Canonical recovery endpoint: full composed state of a message.

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //ID of the message to fetch. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesGetMessage({
    messageId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesGetMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageId** | [**string**] | ID of the message to fetch. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MessageDetailOut**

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
|**403** | No access to the chat the message belongs to. |  -  |
|**404** | Message or its chat does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesGetMessageTurn**
> MessageTurnOut messagesGetMessageTurn(requestParameters: MessageMessagesGetMessageTurnRequest)

Ordered step-messages for a turn (future multi-bubble UI).

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //Public id of any message belonging to the turn. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesGetMessageTurn({
    messageId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesGetMessageTurnRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageId** | [**string**] | Public id of any message belonging to the turn. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MessageTurnOut**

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
|**403** | No access to the chat the message belongs to. |  -  |
|**404** | Message or its chat does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesRephraseMessage**
> Translation messagesRephraseMessage(requestParameters: MessageMessagesRephraseMessageRequest)

Rephrase a message\'s content in the requested style.

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //ID of the message to rephrase. (default to undefined)
let style: 'same' | 'short' | 'long'; //Style of rephrasing: \'same\' (same length), \'short\' (shorter), or \'long\' (longer) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesRephraseMessage({
    messageId,
    style,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesRephraseMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageId** | [**string**] | ID of the message to rephrase. | defaults to undefined|
| **style** | [**&#39;same&#39; | &#39;short&#39; | &#39;long&#39;**]**Array<&#39;same&#39; &#124; &#39;short&#39; &#124; &#39;long&#39;>** | Style of rephrasing: \&#39;same\&#39; (same length), \&#39;short\&#39; (shorter), or \&#39;long\&#39; (longer) | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Translation**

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
|**403** | No access to the message\&#39;s chat, or usage budget exceeded. |  -  |
|**404** | Message, its chat, or owning user does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesResumeMessage**
> any messagesResumeMessage(requestParameters: MessageMessagesResumeMessageRequest)

Approve, reject, or edit the gated tool call that paused this reply, or answer its pending clarification question(s) with \'respond\'.

### Example

```typescript
import {
    Message,
    Configuration,
    ResumeIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //Public id of the assistant reply to resume. (default to undefined)
let resumeIn: ResumeIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesResumeMessage({
    messageId,
    resumeIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesResumeMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **resumeIn** | **ResumeIn**|  | |
| **messageId** | [**string**] | Public id of the assistant reply to resume. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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
|**403** | No access to the chat the message belongs to, or usage budget exceeded (a \&#39;reject\&#39; is still accepted). |  -  |
|**404** | Message or its chat does not exist. |  -  |
|**409** | Message is not an assistant reply awaiting approval or user input. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesSubmitMessage**
> MessageSubmitOut messagesSubmitMessage(requestParameters: MessageMessagesSubmitMessageRequest = {})

Send a multipart message with optional file uploads and enqueue generation.

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let cookieName: string; // (optional) (default to undefined)
let content: string; // (optional) (default to undefined)
let projectId: string; // (optional) (default to undefined)
let chatId: string; // (optional) (default to undefined)
let documentIds: Array<string>; // (optional) (default to undefined)
let files: Array<File>; // (optional) (default to undefined)
let temperature: number; // (optional) (default to undefined)
let reasoningEffort: ReasoningEffortOrAutoEnum; // (optional) (default to undefined)
let similarityTopK: number; // (optional) (default to undefined)
let systemPrompt: string; // (optional) (default to undefined)
let assistantId: string; // (optional) (default to undefined)
let model: string; // (optional) (default to undefined)
let _private: boolean; // (optional) (default to false)
let libraryId: string; // (optional) (default to undefined)
let libraryIds: Array<string>; // (optional) (default to undefined)
let formData: string; // (optional) (default to undefined)
let formFields: string; // (optional) (default to undefined)
let playground: boolean; // (optional) (default to false)
let disabledToolNames: Array<string>; // (optional) (default to undefined)
let pluginApprovals: string; // (optional) (default to undefined)
let autoMode: boolean; // (optional) (default to false)
let annotations: string; // (optional) (default to undefined)
let attachments: string; // (optional) (default to undefined)
let clientAttachment: string; // (optional) (default to undefined)
let openFiles: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesSubmitMessage({
    cookieName,
    content,
    projectId,
    chatId,
    documentIds,
    files,
    temperature,
    reasoningEffort,
    similarityTopK,
    systemPrompt,
    assistantId,
    model,
    _private,
    libraryId,
    libraryIds,
    formData,
    formFields,
    playground,
    disabledToolNames,
    pluginApprovals,
    autoMode,
    annotations,
    attachments,
    clientAttachment,
    openFiles
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesSubmitMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|
| **content** | [**string**] |  | (optional) defaults to undefined|
| **projectId** | [**string**] |  | (optional) defaults to undefined|
| **chatId** | [**string**] |  | (optional) defaults to undefined|
| **documentIds** | **Array&lt;string&gt;** |  | (optional) defaults to undefined|
| **files** | **Array&lt;File&gt;** |  | (optional) defaults to undefined|
| **temperature** | [**number**] |  | (optional) defaults to undefined|
| **reasoningEffort** | **ReasoningEffortOrAutoEnum** |  | (optional) defaults to undefined|
| **similarityTopK** | [**number**] |  | (optional) defaults to undefined|
| **systemPrompt** | [**string**] |  | (optional) defaults to undefined|
| **assistantId** | [**string**] |  | (optional) defaults to undefined|
| **model** | [**string**] |  | (optional) defaults to undefined|
| **_private** | [**boolean**] |  | (optional) defaults to false|
| **libraryId** | [**string**] |  | (optional) defaults to undefined|
| **libraryIds** | **Array&lt;string&gt;** |  | (optional) defaults to undefined|
| **formData** | [**string**] |  | (optional) defaults to undefined|
| **formFields** | [**string**] |  | (optional) defaults to undefined|
| **playground** | [**boolean**] |  | (optional) defaults to false|
| **disabledToolNames** | **Array&lt;string&gt;** |  | (optional) defaults to undefined|
| **pluginApprovals** | [**string**] |  | (optional) defaults to undefined|
| **autoMode** | [**boolean**] |  | (optional) defaults to false|
| **annotations** | [**string**] |  | (optional) defaults to undefined|
| **attachments** | [**string**] |  | (optional) defaults to undefined|
| **clientAttachment** | [**string**] |  | (optional) defaults to undefined|
| **openFiles** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MessageSubmitOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | No access to the chat/project/assistant, or usage budget exceeded. |  -  |
|**404** | Referenced chat or assistant does not exist. |  -  |
|**409** | The chat\&#39;s agent was deleted. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **messagesTranslateMessage**
> Translation messagesTranslateMessage(requestParameters: MessageMessagesTranslateMessageRequest)

Translate a message\'s content into the requested language.

### Example

```typescript
import {
    Message,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Message(configuration);

let messageId: string; //ID of the message to translate. (default to undefined)
let lang: string; //Target language. Preferably RFC 5646 format. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.messagesTranslateMessage({
    messageId,
    lang,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`MessageMessagesTranslateMessageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **messageId** | [**string**] | ID of the message to translate. | defaults to undefined|
| **lang** | [**string**] | Target language. Preferably RFC 5646 format. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Translation**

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
|**403** | No access to the message\&#39;s chat, or usage budget exceeded. |  -  |
|**404** | Message, its chat, or owning user does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

