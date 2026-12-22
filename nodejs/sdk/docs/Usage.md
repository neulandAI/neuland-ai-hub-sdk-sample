# Usage

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**llmMyAgentsUsage**](#llmmyagentsusage) | **GET** /llm/usage/me/agents | Get the agents I used|
|[**llmMyDailyUsage**](#llmmydailyusage) | **GET** /llm/usage/me/daily | Get my tokens per day|
|[**llmMyData**](#llmmydata) | **GET** /llm/usage/me/data | Count the chats and files the HUB stores for me|
|[**llmMyUsageBreakdown**](#llmmyusagebreakdown) | **GET** /llm/usage/me/breakdown | Get my usage by model and by HUB app|
|[**llmMyUsageMonths**](#llmmyusagemonths) | **GET** /llm/usage/me/months | List the months I have usage in|
|[**llmMyUsageSummary**](#llmmyusagesummary) | **GET** /llm/usage/me/summary | Get my monthly cost, budget and activity|

# **llmMyAgentsUsage**
> AgentsUsageResponse llmMyAgentsUsage(requestParameters: UsageLlmMyAgentsUsageRequest = {})

Agents you worked with in the month, with runs, messages and cost.

### Example

```typescript
import {
    Usage,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Usage(configuration);

let month: string; //Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMyAgentsUsage({
    month,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UsageLlmMyAgentsUsageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **month** | [**string**] | Month to report on (YYYY-MM, UTC). Defaults to the current month. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**AgentsUsageResponse**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmMyDailyUsage**
> DailyUsageResponse llmMyDailyUsage(requestParameters: UsageLlmMyDailyUsageRequest = {})

Tokens and cost for every day of the month, with the daily budget line and the days well above it flagged.

### Example

```typescript
import {
    Usage,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Usage(configuration);

let month: string; //Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMyDailyUsage({
    month,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UsageLlmMyDailyUsageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **month** | [**string**] | Month to report on (YYYY-MM, UTC). Defaults to the current month. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**DailyUsageResponse**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmMyData**
> MyDataOut llmMyData(requestParameters: UsageLlmMyDataRequest = {})

Your chats and uploaded files, as of now.

### Example

```typescript
import {
    Usage,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Usage(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMyData({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UsageLlmMyDataRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MyDataOut**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmMyUsageBreakdown**
> UsageBreakdown llmMyUsageBreakdown(requestParameters: UsageLlmMyUsageBreakdownRequest = {})

Your messages per model and your cost per HUB app (chat, agents, workflows, API).

### Example

```typescript
import {
    Usage,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Usage(configuration);

let month: string; //Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMyUsageBreakdown({
    month,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UsageLlmMyUsageBreakdownRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **month** | [**string**] | Month to report on (YYYY-MM, UTC). Defaults to the current month. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UsageBreakdown**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmMyUsageMonths**
> UsageMonths llmMyUsageMonths(requestParameters: UsageLlmMyUsageMonthsRequest = {})

Months to offer in the month picker, newest first.

### Example

```typescript
import {
    Usage,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Usage(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMyUsageMonths({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UsageLlmMyUsageMonthsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UsageMonths**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmMyUsageSummary**
> UsageSummary llmMyUsageSummary(requestParameters: UsageLlmMyUsageSummaryRequest = {})

Your cost against your monthly budget, the month-end projection, messages, tokens and busiest day.

### Example

```typescript
import {
    Usage,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Usage(configuration);

let month: string; //Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional) (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMyUsageSummary({
    month,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`UsageLlmMyUsageSummaryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **month** | [**string**] | Month to report on (YYYY-MM, UTC). Defaults to the current month. | (optional) defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UsageSummary**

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
|**404** | The current user no longer exists. |  -  |
|**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

