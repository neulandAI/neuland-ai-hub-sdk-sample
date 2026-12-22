# Tag

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**tagsDeleteTag**](#tagsdeletetag) | **DELETE** /tags/{tag_id} | Delete a tag|
|[**tagsNewTag**](#tagsnewtag) | **POST** /tags/ | Create a tag|
|[**tagsUpdateTag**](#tagsupdatetag) | **PATCH** /tags/{tag_id} | Rename a tag|

# **tagsDeleteTag**
> tagsDeleteTag(requestParameters: TagTagsDeleteTagRequest)

Delete a tag. CASCADE removes all taggings.

### Example

```typescript
import {
    Tag,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tag(configuration);

let tagId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tagsDeleteTag({
    tagId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TagTagsDeleteTagRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tagId** | [**string**] |  | defaults to undefined|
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
|**403** | Tag belongs to another tenant. |  -  |
|**404** | No tag exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tagsNewTag**
> Tag tagsNewTag(requestParameters: TagTagsNewTagRequest)

Create a new tag in the caller\'s tenant.

### Example

```typescript
import {
    Tag,
    Configuration,
    TagIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tag(configuration);

let tagIn: TagIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tagsNewTag({
    tagIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TagTagsNewTagRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tagIn** | **TagIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Tag**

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

# **tagsUpdateTag**
> Tag tagsUpdateTag(requestParameters: TagTagsUpdateTagRequest)

Rename a tag in the caller\'s tenant.

### Example

```typescript
import {
    Tag,
    Configuration,
    TagIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Tag(configuration);

let tagId: string; // (default to undefined)
let tagIn: TagIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.tagsUpdateTag({
    tagId,
    tagIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TagTagsUpdateTagRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **tagIn** | **TagIn**|  | |
| **tagId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Tag**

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
|**403** | Tag belongs to another tenant. |  -  |
|**404** | No tag exists with the given id. |  -  |
|**422** | Another tag in the tenant already has this name. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

