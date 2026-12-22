# AssistantMarketplace

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**assistantGetCatalogModel**](#assistantgetcatalogmodel) | **GET** /marketplace/assistant/catalog/{catalog_id}/model | Show the model a catalog agent brings and whether install keeps it|
|[**marketplaceAddTagToCatalog**](#marketplaceaddtagtocatalog) | **POST** /marketplace/assistant/catalog/{catalog_id}/tags/{tag_id} | Add Tag To Catalog|
|[**marketplaceInstallFromCatalog**](#marketplaceinstallfromcatalog) | **POST** /marketplace/assistant/catalog/{catalog_id}/install | Install From Catalog|
|[**marketplaceListTools**](#marketplacelisttools) | **GET** /marketplace/assistant/catalog/{catalog_id}/tools | List Tools|
|[**marketplaceRemoveTagFromCatalog**](#marketplaceremovetagfromcatalog) | **DELETE** /marketplace/assistant/catalog/{catalog_id}/tags/{tag_id} | Remove Tag From Catalog|
|[**marketplaceUninstallFromCatalog**](#marketplaceuninstallfromcatalog) | **DELETE** /marketplace/assistant/catalog/{catalog_id}/install | Uninstall From Catalog|

# **assistantGetCatalogModel**
> AssistantCatalogModelOut assistantGetCatalogModel(requestParameters: AssistantMarketplaceAssistantGetCatalogModelRequest)

the model an install copies, and whether the caller may use it.

### Example

```typescript
import {
    AssistantMarketplace,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantMarketplace(configuration);

let catalogId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.assistantGetCatalogModel({
    catalogId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantMarketplaceAssistantGetCatalogModelRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **catalogId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**AssistantCatalogModelOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**404** | No catalog item the caller can see has the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **marketplaceAddTagToCatalog**
> NeulandMarketplaceAssistantSchemasTaggingOut marketplaceAddTagToCatalog(requestParameters: AssistantMarketplaceMarketplaceAddTagToCatalogRequest)

attach a tag (tenant-scoped) to a marketplace catalog item.

### Example

```typescript
import {
    AssistantMarketplace,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantMarketplace(configuration);

let catalogId: string; // (default to undefined)
let tagId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.marketplaceAddTagToCatalog({
    catalogId,
    tagId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantMarketplaceMarketplaceAddTagToCatalogRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **catalogId** | [**string**] |  | defaults to undefined|
| **tagId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**NeulandMarketplaceAssistantSchemasTaggingOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **marketplaceInstallFromCatalog**
> Assistant marketplaceInstallFromCatalog(requestParameters: AssistantMarketplaceMarketplaceInstallFromCatalogRequest)

install a marketplace catalog item into the caller\'s tenant and join as a member.

### Example

```typescript
import {
    AssistantMarketplace,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantMarketplace(configuration);

let catalogId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.marketplaceInstallFromCatalog({
    catalogId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantMarketplaceMarketplaceInstallFromCatalogRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **catalogId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Assistant**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **marketplaceListTools**
> Array<AssistantCatalogToolOut> marketplaceListTools(requestParameters: AssistantMarketplaceMarketplaceListToolsRequest)

list the tools currently attached to an assistant catalog item.

### Example

```typescript
import {
    AssistantMarketplace,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantMarketplace(configuration);

let catalogId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.marketplaceListTools({
    catalogId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantMarketplaceMarketplaceListToolsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **catalogId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<AssistantCatalogToolOut>**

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

# **marketplaceRemoveTagFromCatalog**
> marketplaceRemoveTagFromCatalog(requestParameters: AssistantMarketplaceMarketplaceRemoveTagFromCatalogRequest)

detach a tag from a marketplace catalog item.

### Example

```typescript
import {
    AssistantMarketplace,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantMarketplace(configuration);

let catalogId: string; // (default to undefined)
let tagId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.marketplaceRemoveTagFromCatalog({
    catalogId,
    tagId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantMarketplaceMarketplaceRemoveTagFromCatalogRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **catalogId** | [**string**] |  | defaults to undefined|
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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **marketplaceUninstallFromCatalog**
> marketplaceUninstallFromCatalog(requestParameters: AssistantMarketplaceMarketplaceUninstallFromCatalogRequest)

remove caller\'s membership; delete the materialized assistant if last member leaves.

### Example

```typescript
import {
    AssistantMarketplace,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new AssistantMarketplace(configuration);

let catalogId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.marketplaceUninstallFromCatalog({
    catalogId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`AssistantMarketplaceMarketplaceUninstallFromCatalogRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **catalogId** | [**string**] |  | defaults to undefined|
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
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

