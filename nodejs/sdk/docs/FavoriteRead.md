# FavoriteRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListFavorites**](#v1listfavorites) | **GET** /v1/read/favorites | List the caller\&#39;s favourites|

# **v1ListFavorites**
> any v1ListFavorites(requestParameters: FavoriteReadV1ListFavoritesRequest = {})

The caller\'s favourites whose item they can still read, newest first, each with the item\'s kind (`type`), id (a public id, or a routine\'s id), current `name` and when it was starred (`created_at`). An item the caller lost access to is left out, and comes back when access returns.

### Example

```typescript
import {
    FavoriteRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new FavoriteRead(configuration);

let type: Array<ItemType>; //Only favourites of these kinds. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListFavorites({
    type,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`FavoriteReadV1ListFavoritesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **type** | **Array&lt;ItemType&gt;** | Only favourites of these kinds. | (optional) defaults to undefined|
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

