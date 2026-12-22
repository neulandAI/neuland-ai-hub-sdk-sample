# Prompt

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**promptfoldersCreateFolder**](#promptfolderscreatefolder) | **POST** /prompt-folders | Create a prompt folder|
|[**promptfoldersDeleteFolder**](#promptfoldersdeletefolder) | **DELETE** /prompt-folders/{folder_id} | Delete a prompt folder|
|[**promptfoldersFileItem**](#promptfoldersfileitem) | **PUT** /prompt-folders/{folder_id}/items/{item_id} | File a prompt in a prompt folder|
|[**promptfoldersUnfileItem**](#promptfoldersunfileitem) | **DELETE** /prompt-folders/{folder_id}/items/{item_id} | Take a prompt out of a prompt folder|
|[**promptfoldersUpdateFolder**](#promptfoldersupdatefolder) | **PATCH** /prompt-folders/{folder_id} | Rename a prompt folder or change who sees it|
|[**promptsCreatePrompt**](#promptscreateprompt) | **POST** /prompts/ | Create a prompt|
|[**promptsDeletePrompt**](#promptsdeleteprompt) | **DELETE** /prompts/{prompt_id} | Delete a prompt|
|[**promptsOptimizePrompt**](#promptsoptimizeprompt) | **POST** /prompts/optimize | Optimize a prompt|
|[**promptsUpdatePrompt**](#promptsupdateprompt) | **PATCH** /prompts/{prompt_id} | Update a prompt|
|[**promptsUpdatePromptGroups**](#promptsupdatepromptgroups) | **PUT** /prompts/{prompt_id}/groups | Set prompt group access|

# **promptfoldersCreateFolder**
> PromptFolder promptfoldersCreateFolder(requestParameters: PromptPromptfoldersCreateFolderRequest)

Create a folder owned by the caller in their tenant.

### Example

```typescript
import {
    Prompt,
    Configuration,
    FolderIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let folderIn: FolderIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptfoldersCreateFolder({
    folderIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptfoldersCreateFolderRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderIn** | **FolderIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**PromptFolder**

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
|**403** | Missing CREATE_PROMPTS, or CREATE_PUBLIC_PROMPTS for a public folder. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfoldersDeleteFolder**
> promptfoldersDeleteFolder(requestParameters: PromptPromptfoldersDeleteFolderRequest)

Delete a folder; its creator only. Its items stay, unfiled from it.

### Example

```typescript
import {
    Prompt,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let folderId: string; //Public id of the prompt folder. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptfoldersDeleteFolder({
    folderId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptfoldersDeleteFolderRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderId** | [**string**] | Public id of the prompt folder. | defaults to undefined|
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
|**403** | Not the folder\&#39;s creator, or missing DELETE_PROMPTS. |  -  |
|**404** | No prompt folder with this id the caller can see. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfoldersFileItem**
> promptfoldersFileItem(requestParameters: PromptPromptfoldersFileItemRequest)

File an item the caller can read in one of their own folders. It moves the caller\'s earlier filing of the item, if any; colleagues\' filings of it stay where they are.

### Example

```typescript
import {
    Prompt,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let folderId: string; //Public id of the prompt folder. (default to undefined)
let itemId: string; //Public id of the prompt to file. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptfoldersFileItem({
    folderId,
    itemId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptfoldersFileItemRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderId** | [**string**] | Public id of the prompt folder. | defaults to undefined|
| **itemId** | [**string**] | Public id of the prompt to file. | defaults to undefined|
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
|**403** | Not the folder\&#39;s creator, or missing EDIT_PROMPTS. |  -  |
|**404** | No prompt folder with this id the caller can see, or no prompt with this id the caller can read. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfoldersUnfileItem**
> promptfoldersUnfileItem(requestParameters: PromptPromptfoldersUnfileItemRequest)

Take an item out of one of the caller\'s folders. Works without access to the item, and on one not in the folder.

### Example

```typescript
import {
    Prompt,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let folderId: string; //Public id of the prompt folder. (default to undefined)
let itemId: string; //Public id of the prompt to file. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptfoldersUnfileItem({
    folderId,
    itemId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptfoldersUnfileItemRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderId** | [**string**] | Public id of the prompt folder. | defaults to undefined|
| **itemId** | [**string**] | Public id of the prompt to file. | defaults to undefined|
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
|**403** | Not the folder\&#39;s creator, or missing EDIT_PROMPTS. |  -  |
|**404** | No prompt folder with this id the caller can see. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptfoldersUpdateFolder**
> PromptFolder promptfoldersUpdateFolder(requestParameters: PromptPromptfoldersUpdateFolderRequest)

Rename a folder or make it public or private; its creator only.

### Example

```typescript
import {
    Prompt,
    Configuration,
    FolderUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let folderId: string; //Public id of the prompt folder. (default to undefined)
let folderUpdateIn: FolderUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptfoldersUpdateFolder({
    folderId,
    folderUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptfoldersUpdateFolderRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **folderUpdateIn** | **FolderUpdateIn**|  | |
| **folderId** | [**string**] | Public id of the prompt folder. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**PromptFolder**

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
|**403** | Not the folder\&#39;s creator, missing EDIT_PROMPTS, or missing CREATE_PUBLIC_PROMPTS to make it public. |  -  |
|**404** | No prompt folder with this id the caller can see. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptsCreatePrompt**
> Prompt promptsCreatePrompt(requestParameters: PromptPromptsCreatePromptRequest)

Create a saved prompt for the current user.

### Example

```typescript
import {
    Prompt,
    Configuration,
    PromptIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let promptIn: PromptIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptsCreatePrompt({
    promptIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptsCreatePromptRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **promptIn** | **PromptIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Prompt**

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
|**403** | Only admins may create public prompts. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptsDeletePrompt**
> promptsDeletePrompt(requestParameters: PromptPromptsDeletePromptRequest)

Delete a prompt owned by the current user. Editors may not delete.

### Example

```typescript
import {
    Prompt,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let promptId: string; //Public id of the prompt to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptsDeletePrompt({
    promptId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptsDeletePromptRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **promptId** | [**string**] | Public id of the prompt to delete. | defaults to undefined|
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
|**403** | Not the owner of this prompt. |  -  |
|**404** | No prompt exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptsOptimizePrompt**
> PromptOptimizeOut promptsOptimizePrompt(requestParameters: PromptPromptsOptimizePromptRequest)

Rewrite a draft prompt into a clearer, better-structured version using an LLM.

### Example

```typescript
import {
    Prompt,
    Configuration,
    PromptOptimizeIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let promptOptimizeIn: PromptOptimizeIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptsOptimizePrompt({
    promptOptimizeIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptsOptimizePromptRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **promptOptimizeIn** | **PromptOptimizeIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**PromptOptimizeOut**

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
|**403** | Usage budget exceeded. |  -  |
|**404** | Current user does not exist. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptsUpdatePrompt**
> Prompt promptsUpdatePrompt(requestParameters: PromptPromptsUpdatePromptRequest)

Update a prompt the current user owns or has been given edit rights on.

### Example

```typescript
import {
    Prompt,
    Configuration,
    PromptIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let promptId: string; //Public id of the prompt to update. (default to undefined)
let promptIn: PromptIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptsUpdatePrompt({
    promptId,
    promptIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptsUpdatePromptRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **promptIn** | **PromptIn**|  | |
| **promptId** | [**string**] | Public id of the prompt to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Prompt**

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
|**403** | Not an editor, or only admins may make a prompt public. |  -  |
|**404** | No prompt exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **promptsUpdatePromptGroups**
> Array<PromptGroupOut> promptsUpdatePromptGroups(requestParameters: PromptPromptsUpdatePromptGroupsRequest)

Grant or update prompt access for user groups (replaces the current set).  A group is granted use of the prompt (`viewer`).

### Example

```typescript
import {
    Prompt,
    Configuration,
    PromptGroupsIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Prompt(configuration);

let promptId: string; //Public id of the prompt. (default to undefined)
let promptGroupsIn: PromptGroupsIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.promptsUpdatePromptGroups({
    promptId,
    promptGroupsIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptPromptsUpdatePromptGroupsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **promptGroupsIn** | **PromptGroupsIn**|  | |
| **promptId** | [**string**] | Public id of the prompt. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<PromptGroupOut>**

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
|**403** | Not the owner of this prompt. |  -  |
|**404** | Prompt does not exist, or one or more groups not found. |  -  |
|**409** | The prompt is public; public prompts cannot be shared with groups. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

