# WorkflowRead

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1GetWorkflow**](#v1getworkflow) | **GET** /v1/read/workflows/{public_id} | One workflow, if readable|
|[**v1GetWorkflowRun**](#v1getworkflowrun) | **GET** /v1/read/workflow-runs/{public_id} | One run with its node stats|
|[**v1ListWorkflowRuns**](#v1listworkflowruns) | **GET** /v1/read/workflow-runs | Run history of one workflow|
|[**v1ListWorkflows**](#v1listworkflows) | **GET** /v1/read/workflows | List the workflows the caller may read|

# **v1GetWorkflow**
> any v1GetWorkflow(requestParameters: WorkflowReadV1GetWorkflowRequest)

The workflow with the caller\'s tier and its newest run.

### Example

```typescript
import {
    WorkflowRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new WorkflowRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetWorkflow({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowReadV1GetWorkflowRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1GetWorkflowRun**
> any v1GetWorkflowRun(requestParameters: WorkflowReadV1GetWorkflowRunRequest)

The run with counts of its started, completed and failed nodes.

### Example

```typescript
import {
    WorkflowRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new WorkflowRead(configuration);

let publicId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GetWorkflowRun({
    publicId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowReadV1GetWorkflowRunRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publicId** | [**string**] |  | defaults to undefined|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ListWorkflowRuns**
> any v1ListWorkflowRuns(requestParameters: WorkflowReadV1ListWorkflowRunsRequest)

Runs newest first; readable exactly when the workflow is.

### Example

```typescript
import {
    WorkflowRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new WorkflowRead(configuration);

let workflow: string; //The workflow\'s public id. (default to undefined)
let status: Array<string>; //Keep only runs in these states. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 20)
let offset: number; //Rows to skip. (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListWorkflowRuns({
    workflow,
    status,
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowReadV1ListWorkflowRunsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflow** | [**string**] | The workflow\&#39;s public id. | defaults to undefined|
| **status** | **Array&lt;string&gt;** | Keep only runs in these states. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 20|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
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
|**404** | Missing, in another tenant, or not readable by the caller. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ListWorkflows**
> any v1ListWorkflows(requestParameters: WorkflowReadV1ListWorkflowsRequest = {})

Visible workflows, most recently updated first, each with its newest run.

### Example

```typescript
import {
    WorkflowRead,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new WorkflowRead(configuration);

let search: string; //Case-insensitive name filter. (optional) (default to undefined)
let chat: string; //Only this chat\'s workflow. (optional) (default to undefined)
let limit: number; //Page size, at most 200. (optional) (default to 50)
let offset: number; //Rows to skip. (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListWorkflows({
    search,
    chat,
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowReadV1ListWorkflowsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **search** | [**string**] | Case-insensitive name filter. | (optional) defaults to undefined|
| **chat** | [**string**] | Only this chat\&#39;s workflow. | (optional) defaults to undefined|
| **limit** | [**number**] | Page size, at most 200. | (optional) defaults to 50|
| **offset** | [**number**] | Rows to skip. | (optional) defaults to 0|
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

