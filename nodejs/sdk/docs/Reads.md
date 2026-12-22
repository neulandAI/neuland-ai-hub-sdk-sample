# Reads

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ListRoutineApprovals**](#v1listroutineapprovals) | **GET** /v1/read/routine-approvals | Pending approvals the caller may see|
|[**v1ListRoutineRuns**](#v1listroutineruns) | **GET** /v1/read/routine-runs | A readable routine\&#39;s runs, newest first|
|[**v1ListRoutines**](#v1listroutines) | **GET** /v1/read/routines | The routines the caller may read|

# **v1ListRoutineApprovals**
> any v1ListRoutineApprovals(requestParameters: ReadsV1ListRoutineApprovalsRequest = {})

Of routines the caller reads: those they may decide, and those of routines they sponsor, newest first.

### Example

```typescript
import {
    Reads,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Reads(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListRoutineApprovals({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ReadsV1ListRoutineApprovalsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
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

# **v1ListRoutineRuns**
> any v1ListRoutineRuns(requestParameters: ReadsV1ListRoutineRunsRequest)

`run_id` and `run` per run, with `run` that one run with its `detail` too; none for a routine the caller may not read.

### Example

```typescript
import {
    Reads,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Reads(configuration);

let routine: string; //The routine\'s id. (default to undefined)
let run: string; //Only this run, in full. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 20)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListRoutineRuns({
    routine,
    run,
    limit,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ReadsV1ListRoutineRunsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routine** | [**string**] | The routine\&#39;s id. | defaults to undefined|
| **run** | [**string**] | Only this run, in full. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 20|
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

# **v1ListRoutines**
> any v1ListRoutines(requestParameters: ReadsV1ListRoutinesRequest = {})

Newest first, once nnext has pushed them, each with the caller\'s strongest role, whether their own grant lets them run it, and the arming asks its triggers that are off wait on (`arm_requests`).

### Example

```typescript
import {
    Reads,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Reads(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListRoutines({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ReadsV1ListRoutinesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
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

