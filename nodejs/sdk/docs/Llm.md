# Llm

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**llmAgentUsage**](#llmagentusage) | **POST** /llm/usage/agents | Usage per agent with sessions, users and names|
|[**llmApiKeyInventory**](#llmapikeyinventory) | **POST** /llm/usage/api/keys | API key inventory with idleness and expiry flags|
|[**llmCostMovers**](#llmcostmovers) | **POST** /llm/insights/movers | Biggest cost movers and the most-expensive model vs the prior period|
|[**llmGetCost**](#llmgetcost) | **POST** /llm/cost | [Deprecated] LLM cost metrics — superseded by POST /llm/usage|
|[**llmGetUsageCosts**](#llmgetusagecosts) | **POST** /llm/services/cost | [Deprecated] External service usage costs — superseded by POST /llm/usage|
|[**llmLlmTotalTokens**](#llmllmtotaltokens) | **POST** /llm/tokens | [Deprecated] Token usage metrics — superseded by POST /llm/usage|
|[**llmMessageTokens**](#llmmessagetokens) | **POST** /llm/usage/messages | Token usage aggregated across messages (avg tokens per message)|
|[**llmSubtenantUsage**](#llmsubtenantusage) | **POST** /llm/usage/subtenants | Usage rolled up across a parent tenant and its direct children|
|[**llmUsageExport**](#llmusageexport) | **POST** /llm/usage/export | Usage aggregation as a CSV download|
|[**llmUsageQuery**](#llmusagequery) | **POST** /llm/usage | Unified usage aggregation (cost/tokens/requests by dimension)|
|[**llmUtilization**](#llmutilization) | **POST** /llm/insights/utilization | Idle assistants and license utilization|

# **llmAgentUsage**
> AgentUsageResponse llmAgentUsage(requestParameters: LlmLlmAgentUsageRequest)

Per-agent usage, sessions and users for the tenant.

### Example

```typescript
import {
    Llm,
    Configuration,
    DateWindowRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let dateWindowRequest: DateWindowRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmAgentUsage({
    dateWindowRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmAgentUsageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **dateWindowRequest** | **DateWindowRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**AgentUsageResponse**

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
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmApiKeyInventory**
> ApiKeyInventoryResponse llmApiKeyInventory(requestParameters: LlmLlmApiKeyInventoryRequest)

List the tenant\'s API keys, flagging idle and soon-expiring ones.

### Example

```typescript
import {
    Llm,
    Configuration,
    ApiKeyInventoryRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let apiKeyInventoryRequest: ApiKeyInventoryRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmApiKeyInventory({
    apiKeyInventoryRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmApiKeyInventoryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **apiKeyInventoryRequest** | **ApiKeyInventoryRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**ApiKeyInventoryResponse**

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
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmCostMovers**
> MoversResponse llmCostMovers(requestParameters: LlmLlmCostMoversRequest)

Period-over-period per-model cost deltas for the tenant.

### Example

```typescript
import {
    Llm,
    Configuration,
    DateWindowRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let dateWindowRequest: DateWindowRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmCostMovers({
    dateWindowRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmCostMoversRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **dateWindowRequest** | **DateWindowRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MoversResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | date_start is too early for a previous period of equal length. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmGetCost**
> TimeseriesResponse llmGetCost(requestParameters: LlmLlmGetCostRequest)

Return current-month total LLM cost and per-model cost timeseries for the tenant.

### Example

```typescript
import {
    Llm,
    Configuration,
    UsageRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let usageRequest: UsageRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmGetCost({
    usageRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmGetCostRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **usageRequest** | **UsageRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TimeseriesResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Custom granularity requires both date_start and date_end. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmGetUsageCosts**
> UsageCostResponse llmGetUsageCosts(requestParameters: LlmLlmGetUsageCostsRequest)

Return non-LLM service usage costs aggregated by source, model, and time period.

### Example

```typescript
import {
    Llm,
    Configuration,
    UsageCostRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let usageCostRequest: UsageCostRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmGetUsageCosts({
    usageCostRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmGetUsageCostsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **usageCostRequest** | **UsageCostRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UsageCostResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Custom granularity requires both date_start and date_end. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmLlmTotalTokens**
> TokensTimeseriesResponse llmLlmTotalTokens(requestParameters: LlmLlmLlmTotalTokensRequest)

Return current-month token totals and per-model token timeseries for the tenant.

### Example

```typescript
import {
    Llm,
    Configuration,
    UsageRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let usageRequest: UsageRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmLlmTotalTokens({
    usageRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmLlmTotalTokensRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **usageRequest** | **UsageRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TokensTimeseriesResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Custom granularity requires both date_start and date_end. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmMessageTokens**
> MessageTokensResponse llmMessageTokens(requestParameters: LlmLlmMessageTokensRequest)

Tenant-wide message-level token usage (count, totals, average).

### Example

```typescript
import {
    Llm,
    Configuration,
    DateWindowRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let dateWindowRequest: DateWindowRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmMessageTokens({
    dateWindowRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmMessageTokensRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **dateWindowRequest** | **DateWindowRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**MessageTokensResponse**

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
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmSubtenantUsage**
> SubtenantUsageResponse llmSubtenantUsage(requestParameters: LlmLlmSubtenantUsageRequest)

Per-tenant usage for the caller\'s tenant plus its direct child tenants.

### Example

```typescript
import {
    Llm,
    Configuration,
    DateWindowRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let dateWindowRequest: DateWindowRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmSubtenantUsage({
    dateWindowRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmSubtenantUsageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **dateWindowRequest** | **DateWindowRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**SubtenantUsageResponse**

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
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmUsageExport**
> llmUsageExport(requestParameters: LlmLlmUsageExportRequest)

Export what `/llm/usage` returns for the same body as a CSV file.  The same gates apply: personal dimensions need the tenant\'s user-level analytics opt-in, and users and API keys carry names (users also an email) only when the tenant reveals names; otherwise their pseudonyms. Group ids become names, and assistant and project ids too where the caller may read them, as on the dashboard; the rest stay ids. Only the caller\'s tenant is ever read. The file is never cut short: a result over the export cap is a 400 unless the body asks for a top-N `limit`.

### Example

```typescript
import {
    Llm,
    Configuration,
    UsageQueryRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let usageQueryRequest: UsageQueryRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmUsageExport({
    usageQueryRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmUsageExportRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **usageQueryRequest** | **UsageQueryRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: text/csv, application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | The rows &#x60;/llm/usage&#x60; returns for the same body, as CSV. |  -  |
|**400** | Too many group_by dimensions, or more rows than an export allows. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required, or user-level analytics is not enabled for the tenant. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmUsageQuery**
> UsageQueryResponse llmUsageQuery(requestParameters: LlmLlmUsageQueryRequest)

Aggregate the tenant\'s usage by any combination of dimensions and time bucket.

### Example

```typescript
import {
    Llm,
    Configuration,
    UsageQueryRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let usageQueryRequest: UsageQueryRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmUsageQuery({
    usageQueryRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmUsageQueryRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **usageQueryRequest** | **UsageQueryRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UsageQueryResponse**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**400** | Too many group_by dimensions. |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required, or user-level analytics is not enabled for the tenant. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llmUtilization**
> UtilizationResponse llmUtilization(requestParameters: LlmLlmUtilizationRequest)

Idle assistants and license-utilization counts for the tenant.

### Example

```typescript
import {
    Llm,
    Configuration,
    UtilizationRequest
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Llm(configuration);

let utilizationRequest: UtilizationRequest; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.llmUtilization({
    utilizationRequest,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`LlmLlmUtilizationRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **utilizationRequest** | **UtilizationRequest**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**UtilizationResponse**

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
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

