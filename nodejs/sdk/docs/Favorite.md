# Favorite

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**favoritesAddFavorite**](#favoritesaddfavorite) | **PUT** /favorites/{item_type}/{item_id} | Star an item|
|[**favoritesRemoveFavorite**](#favoritesremovefavorite) | **DELETE** /favorites/{item_type}/{item_id} | Unstar an item|

# **favoritesAddFavorite**
> favoritesAddFavorite(requestParameters: FavoriteFavoritesAddFavoriteRequest)

Star an item the caller can read. Starring it again changes nothing.

### Example

```typescript
import {
    Favorite,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Favorite(configuration);

let itemType: 'agent' | 'project' | 'prompt' | 'knowledge' | 'app' | 'workflow' | 'routine' | 'chat'; //Kind of item. (default to undefined)
let itemId: string; //The item\'s public id, or a routine\'s id for a routine. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.favoritesAddFavorite({
    itemType,
    itemId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`FavoriteFavoritesAddFavoriteRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **itemType** | [**&#39;agent&#39; | &#39;project&#39; | &#39;prompt&#39; | &#39;knowledge&#39; | &#39;app&#39; | &#39;workflow&#39; | &#39;routine&#39; | &#39;chat&#39;**]**Array<&#39;agent&#39; &#124; &#39;project&#39; &#124; &#39;prompt&#39; &#124; &#39;knowledge&#39; &#124; &#39;app&#39; &#124; &#39;workflow&#39; &#124; &#39;routine&#39; &#124; &#39;chat&#39;>** | Kind of item. | defaults to undefined|
| **itemId** | [**string**] | The item\&#39;s public id, or a routine\&#39;s id for a routine. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: Not defined


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**204** | Successful Response |  -  |
|**404** | No such item, or the caller cannot read it. |  -  |
|**422** | The caller already has 500 favourites. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **favoritesRemoveFavorite**
> favoritesRemoveFavorite(requestParameters: FavoriteFavoritesRemoveFavoriteRequest)

Unstar an item. Works without access to it, and on one never starred; only a malformed id is a 404.

### Example

```typescript
import {
    Favorite,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Favorite(configuration);

let itemType: 'agent' | 'project' | 'prompt' | 'knowledge' | 'app' | 'workflow' | 'routine' | 'chat'; //Kind of item. (default to undefined)
let itemId: string; //The item\'s public id, or a routine\'s id for a routine. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.favoritesRemoveFavorite({
    itemType,
    itemId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`FavoriteFavoritesRemoveFavoriteRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **itemType** | [**&#39;agent&#39; | &#39;project&#39; | &#39;prompt&#39; | &#39;knowledge&#39; | &#39;app&#39; | &#39;workflow&#39; | &#39;routine&#39; | &#39;chat&#39;**]**Array<&#39;agent&#39; &#124; &#39;project&#39; &#124; &#39;prompt&#39; &#124; &#39;knowledge&#39; &#124; &#39;app&#39; &#124; &#39;workflow&#39; &#124; &#39;routine&#39; &#124; &#39;chat&#39;>** | Kind of item. | defaults to undefined|
| **itemId** | [**string**] | The item\&#39;s public id, or a routine\&#39;s id for a routine. | defaults to undefined|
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
|**404** | No such item, or the caller cannot read it. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

