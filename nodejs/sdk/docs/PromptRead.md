# PromptRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListPrompts**](#v1listprompts) | **GET** /v1/read/prompts | List the prompts the caller may read|

# **v1ListPrompts**
> any v1ListPrompts(requestParameters: PromptReadV1ListPromptsRequest = {})

The caller\'s own, shared and public prompts, newest first.

### Example

```typescript
import {
    PromptRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new PromptRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let isPublic: boolean; //True: only public prompts; false: only private. (optional) (default to undefined)
let createdFrom: string; //Only prompts created at or after this time. (optional) (default to undefined)
let createdTo: string; //Only prompts created at or before this time. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 50)
let offset: number; //Rows to skip. (optional) (default to 0)
let count: boolean; //Return only {\'count\': n} for the same filters. (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListPrompts({
    search,
    isPublic,
    createdFrom,
    createdTo,
    limit,
    offset,
    count,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`PromptReadV1ListPromptsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **isPublic** | [**boolean**] | True: only public prompts; false: only private. | (optional) defaults to undefined|
| **createdFrom** | [**string**] | Only prompts created at or after this time. | (optional) defaults to undefined|
| **createdTo** | [**string**] | Only prompts created at or before this time. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 50|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
| **count** | [**boolean**] | Return only {\&#39;count\&#39;: n} for the same filters. | (optional) defaults to false|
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

