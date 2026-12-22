# Rating

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**ratingsRemove**](#ratingsremove) | **DELETE** /ratings/{rateable_type}/{rateable_id} | Delete a rating|
|[**ratingsUpsert**](#ratingsupsert) | **POST** /ratings/ | Upsert a rating|

# **ratingsRemove**
> ratingsRemove(requestParameters: RatingRatingsRemoveRequest)

Delete the caller\'s rating for the target resource.

### Example

```typescript
import {
    Rating,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Rating(configuration);

let rateableType: 'ASSISTANT_CATALOG' | 'COMMUNITY_ASSISTANT' | 'APP_CATALOG'; //Kind of resource whose rating to delete. (default to undefined)
let rateableId: string; //Public id of the resource whose rating to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.ratingsRemove({
    rateableType,
    rateableId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RatingRatingsRemoveRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **rateableType** | [**&#39;ASSISTANT_CATALOG&#39; | &#39;COMMUNITY_ASSISTANT&#39; | &#39;APP_CATALOG&#39;**]**Array<&#39;ASSISTANT_CATALOG&#39; &#124; &#39;COMMUNITY_ASSISTANT&#39; &#124; &#39;APP_CATALOG&#39;>** | Kind of resource whose rating to delete. | defaults to undefined|
| **rateableId** | [**string**] | Public id of the resource whose rating to delete. | defaults to undefined|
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
|**404** | You have not rated this resource. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **ratingsUpsert**
> Rating ratingsUpsert(requestParameters: RatingRatingsUpsertRequest)

Upsert the caller\'s rating for the target resource.

### Example

```typescript
import {
    Rating,
    Configuration,
    RatingIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Rating(configuration);

let ratingIn: RatingIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.ratingsUpsert({
    ratingIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RatingRatingsUpsertRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **ratingIn** | **RatingIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Rating**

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
|**403** | The target resource is not in your tenant. |  -  |
|**404** | The target resource does not exist. |  -  |
|**409** | The target resource cannot be rated (deprecated catalog item, or an assistant that is not community-shared or not ready). |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

