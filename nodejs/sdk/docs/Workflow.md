# Workflow

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**workflowsCancelWorkflowRun**](#workflowscancelworkflowrun) | **POST** /workflows/{workflow_id}/runs/{run_id}/cancel | Cancel Workflow Run|
|[**workflowsCreateRun**](#workflowscreaterun) | **POST** /workflows/{workflow_id}/runs | Create Run|
|[**workflowsCreateRunStreamToken**](#workflowscreaterunstreamtoken) | **POST** /workflows/{workflow_id}/runs/{run_id}/stream-token | Create Run Stream Token|
|[**workflowsCreateWorkflow**](#workflowscreateworkflow) | **POST** /workflows/ | Create Workflow|
|[**workflowsDeleteWorkflow**](#workflowsdeleteworkflow) | **DELETE** /workflows/{workflow_id} | Delete Workflow|
|[**workflowsRefineWorkflow**](#workflowsrefineworkflow) | **POST** /workflows/{workflow_id}/chat | Refine Workflow|
|[**workflowsStreamRunEvents**](#workflowsstreamrunevents) | **POST** /workflows/{workflow_id}/runs/{run_id}/events | Stream Run Events|
|[**workflowsUpdateWorkflow**](#workflowsupdateworkflow) | **PATCH** /workflows/{workflow_id} | Update Workflow|

# **workflowsCancelWorkflowRun**
> RunCancelOut workflowsCancelWorkflowRun(requestParameters: WorkflowWorkflowsCancelWorkflowRunRequest)

Stop a pending or running run. Owner-only. Only this run stops: no further step starts, the step in progress is aborted, and what earlier steps produced stays. The run ends as ``cancelled`` — neither failed nor done, so the next run processes its items again — and a new run can start right away. A run that already ended is left as it is; ``status`` reports its end state either way.

### Example

```typescript
import {
    Workflow,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let runId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsCancelWorkflowRun({
    workflowId,
    runId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsCancelWorkflowRunRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowId** | [**string**] |  | defaults to undefined|
| **runId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**RunCancelOut**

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

# **workflowsCreateRun**
> RunCreateOut workflowsCreateRun(requestParameters: WorkflowWorkflowsCreateRunRequest)

Trigger a manual run. Owner-only, because the run executes as the owner. Inserts a pending run, mints a run-scoped stream token, and enqueues execution on the ``heavy`` queue.  Rejected with 409 while another run of the workflow is pending or running — the detail carries that run\'s id so the client can attach to it. Overlapping runs read the same window (a list cursor advances only once a run finishes), so a second run would process — and deliver — the same items again. The scheduler skips busy slots for the same reason.

### Example

```typescript
import {
    Workflow,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsCreateRun({
    workflowId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsCreateRunRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**RunCreateOut**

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

# **workflowsCreateRunStreamToken**
> StreamTokenOut workflowsCreateRunStreamToken(requestParameters: WorkflowWorkflowsCreateRunStreamTokenRequest)

Mint a fresh stream token to replay a historical run. Owner-only.

### Example

```typescript
import {
    Workflow,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let runId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsCreateRunStreamToken({
    workflowId,
    runId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsCreateRunStreamTokenRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowId** | [**string**] |  | defaults to undefined|
| **runId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**StreamTokenOut**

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

# **workflowsCreateWorkflow**
> Workflow workflowsCreateWorkflow(requestParameters: WorkflowWorkflowsCreateWorkflowRequest)

Create a new workflow with an empty spec. Rejected with 400 once the tenant is at its active-workflow quota.

### Example

```typescript
import {
    Workflow,
    Configuration,
    WorkflowIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowIn: WorkflowIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsCreateWorkflow({
    workflowIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsCreateWorkflowRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowIn** | **WorkflowIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Workflow**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **workflowsDeleteWorkflow**
> workflowsDeleteWorkflow(requestParameters: WorkflowWorkflowsDeleteWorkflowRequest)

Delete a workflow. Owner only — an editor may change one but not remove it.

### Example

```typescript
import {
    Workflow,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsDeleteWorkflow({
    workflowId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsDeleteWorkflowRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowId** | [**string**] |  | defaults to undefined|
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

# **workflowsRefineWorkflow**
> WorkflowChatOut workflowsRefineWorkflow(requestParameters: WorkflowWorkflowsRefineWorkflowRequest)

Refine a workflow\'s spec via the main chat orchestrator. Synchronous; owner or editor.  Loads the workflow\'s linked chat history + current spec into the same `achat` orchestrator (authoring prompt, no tools bound), persists the user + assistant turns, and returns the assistant\'s prose (spec block stripped) plus the parsed spec (null when no ``<workflow_spec>`` block was emitted).  A workflow still unsaved after a clarifying round means the user answered and was asked again, and the prompt\'s \"ask at most once\" rule does not reliably hold — so asking stops deterministically from then on. A reply that emits no spec and asks nothing is reported as an error: otherwise the caller shows success prose over an unchanged workflow.

### Example

```typescript
import {
    Workflow,
    Configuration,
    WorkflowChatIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let workflowChatIn: WorkflowChatIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsRefineWorkflow({
    workflowId,
    workflowChatIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsRefineWorkflowRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowChatIn** | **WorkflowChatIn**|  | |
| **workflowId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**WorkflowChatOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **workflowsStreamRunEvents**
> workflowsStreamRunEvents(requestParameters: WorkflowWorkflowsStreamRunEventsRequest)

Server-sent event stream for a run. Authed by the run-scoped stream token in ``Authorization: Bearer <token>`` (not the standard Hub bearer), so the FE consumes it via ``fetch`` + ``ReadableStream``. Ends with ``data: [DONE]``.  Every persisted event carries its ``id``; a reconnecting client passes the last one it saw as ``after`` and resumes there instead of replaying the run. A ``node_completed`` result larger than STREAM_RESULT_MAX_CHARS is replaced by ``result_omitted: {\"chars\": n}``: a fan-out over full documents made each replay megabytes, while a typical deliverable (a summary, a generated text) still streams. The full result stays in ``workflow_run_events``.

### Example

```typescript
import {
    Workflow,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let runId: string; // (default to undefined)

const { status, data } = await apiInstance.workflowsStreamRunEvents({
    workflowId,
    runId
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsStreamRunEventsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowId** | [**string**] |  | defaults to undefined|
| **runId** | [**string**] |  | defaults to undefined|


### Return type

void (empty response body)

### Authorization

[OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/event-stream, application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **workflowsUpdateWorkflow**
> Workflow workflowsUpdateWorkflow(requestParameters: WorkflowWorkflowsUpdateWorkflowRequest)

Update a workflow. Its owner, or anyone it has been shared with as editor.  Arming a disabled draft is a create as far as the quota is concerned — the cap counts enabled rows, so without a check here a tenant at cap would simply enable its old drafts. The lock therefore re-reads the row: a concurrent disable would otherwise leave this request\'s copy claiming the workflow is already enabled, turning the arming into an unchecked no-op.  The assistant-chat gate below only covers enable/timezone-only updates; a spec PATCH already ran it inside `_validate_runnable_spec`.

### Example

```typescript
import {
    Workflow,
    Configuration,
    WorkflowUpdateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Workflow(configuration);

let workflowId: string; // (default to undefined)
let workflowUpdateIn: WorkflowUpdateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.workflowsUpdateWorkflow({
    workflowId,
    workflowUpdateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`WorkflowWorkflowsUpdateWorkflowRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **workflowUpdateIn** | **WorkflowUpdateIn**|  | |
| **workflowId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Workflow**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

