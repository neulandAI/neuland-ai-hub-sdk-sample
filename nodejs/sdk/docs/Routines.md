# Routines

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ActivateRoutine**](#v1activateroutine) | **POST** /v1/routines | Activate a .routine.yaml, or a .routine.md onto a named agent|
|[**v1ArmTrigger**](#v1armtrigger) | **PUT** /v1/routines/{routine_id}/triggers/{trigger_id}/arm | Arm a trigger|
|[**v1DecideApproval**](#v1decideapproval) | **POST** /v1/routines/approvals/{approval_id}/decision | Approve or reject an ask|
|[**v1DisarmTrigger**](#v1disarmtrigger) | **DELETE** /v1/routines/{routine_id}/triggers/{trigger_id}/arm | Disarm a trigger|
|[**v1NamedAgents**](#v1namedagents) | **GET** /v1/routines/agents | The caller\&#39;s named agents, which a playbook is activated onto|
|[**v1PauseRoutine**](#v1pauseroutine) | **POST** /v1/routines/{routine_id}/pause | Hold a Routine|
|[**v1PublishVersion**](#v1publishversion) | **POST** /v1/routines/{routine_id}/versions | Publish a new version and make it live|
|[**v1ResumeRoutine**](#v1resumeroutine) | **POST** /v1/routines/{routine_id}/resume | Resume a held Routine|
|[**v1RetireRoutine**](#v1retireroutine) | **DELETE** /v1/routines/{routine_id} | Retire a Routine|
|[**v1StartRun**](#v1startrun) | **POST** /v1/routines/{routine_id}/triggers/{trigger_id}/runs | Run a Routine now|
|[**v1StopRun**](#v1stoprun) | **POST** /v1/routines/{routine_id}/runs/{run_id}/stop | Stop an open run|

# **v1ActivateRoutine**
> any v1ActivateRoutine(requestParameters: RoutinesV1ActivateRoutineRequest)

nnext\'s answer as it gave it: 201 `{routine_id, request_id, triggers_off}` (the ask it opened to read the agent\'s playbooks, and the wakes nobody armed yet, each null when there is none to name), 422 `{problems}`, or 409 `{routine_id}` when the user already has this definition\'s Routine (for a playbook, the picked agent already holds one of its name), which takes it as a new version instead (`publish_version`, which then keeps the chat). The Hub holds the caller as owner; a new Routine keeps the space it came from, so its page can lead back to that chat.

### Example

```typescript
import {
    Routines,
    Configuration,
    ActivateBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let activateBody: ActivateBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ActivateRoutine({
    activateBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1ActivateRoutineRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **activateBody** | **ActivateBody**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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

# **v1ArmTrigger**
> any v1ArmTrigger(requestParameters: RoutinesV1ArmTriggerRequest)

nnext arms it (204), which the Hub\'s copy shows at once, or asks the agent\'s owner first: 202, or 409 for the same ask already open, each with the ask\'s `request_id`, which the Hub keeps to tell the caller how it ends.

### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let triggerId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ArmTrigger({
    routineId,
    triggerId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1ArmTriggerRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routineId** | [**string**] |  | defaults to undefined|
| **triggerId** | [**string**] |  | defaults to undefined|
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

# **v1DecideApproval**
> any v1DecideApproval(requestParameters: RoutinesV1DecideApprovalRequest)

A named agent\'s ask, answered at the agent plane: the only approval nnext syncs. One the Hub holds no copy of for the caller\'s tenant is a 404; an older gate\'s approval (`routine.write` and the like) has nobody left to decide it, since nnext removed its approvals service, so it is a 410 and nnext is not asked.

### Example

```typescript
import {
    Routines,
    Configuration,
    DecisionBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let approvalId: string; // (default to undefined)
let decisionBody: DecisionBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1DecideApproval({
    approvalId,
    decisionBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1DecideApprovalRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **decisionBody** | **DecisionBody**|  | |
| **approvalId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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

# **v1DisarmTrigger**
> any v1DisarmTrigger(requestParameters: RoutinesV1DisarmTriggerRequest)


### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let triggerId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1DisarmTrigger({
    routineId,
    triggerId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1DisarmTriggerRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routineId** | [**string**] |  | defaults to undefined|
| **triggerId** | [**string**] |  | defaults to undefined|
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

# **v1NamedAgents**
> any v1NamedAgents(requestParameters: RoutinesV1NamedAgentsRequest = {})

nnext\'s `GET /v1/agents` as it answered it: `{items}`, the caller\'s own named agents, active and disabled (nnext makes a person\'s preset agent on their first read, so only someone who may activate one asks). The activate picker offers the active ones.

### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1NamedAgents({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1NamedAgentsRequest`).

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

# **v1PauseRoutine**
> any v1PauseRoutine(requestParameters: RoutinesV1PauseRoutineRequest)


### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PauseRoutine({
    routineId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1PauseRoutineRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routineId** | [**string**] |  | defaults to undefined|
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

# **v1PublishVersion**
> any v1PublishVersion(requestParameters: RoutinesV1PublishVersionRequest)

A graph\'s version is published, then made live. A playbook\'s publish is its agent\'s grantor\'s yes, so nnext makes it live itself, and a change to its walls leaves its wakes off until they are armed again (`walls_changed`); the chat it came from (`space_id`) becomes its source only once nnext took it.

### Example

```typescript
import {
    Routines,
    Configuration,
    VersionBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let versionBody: VersionBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PublishVersion({
    routineId,
    versionBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1PublishVersionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **versionBody** | **VersionBody**|  | |
| **routineId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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

# **v1ResumeRoutine**
> any v1ResumeRoutine(requestParameters: RoutinesV1ResumeRoutineRequest)


### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ResumeRoutine({
    routineId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1ResumeRoutineRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routineId** | [**string**] |  | defaults to undefined|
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

# **v1RetireRoutine**
> any v1RetireRoutine(requestParameters: RoutinesV1RetireRoutineRequest)

nnext retires it for an owner; once it erased it (204, not a 202 still under way), the Hub drops the routine\'s roles. A named agent is not deleted from the Hub (403): its automations run on it, and nnext gives a person no second one. `retire_routines` is what nnext asks for to delete an agent that still runs automations.

### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let retireRoutines: boolean; // (optional) (default to false)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RetireRoutine({
    routineId,
    retireRoutines,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1RetireRoutineRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routineId** | [**string**] |  | defaults to undefined|
| **retireRoutines** | [**boolean**] |  | (optional) defaults to false|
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

# **v1StartRun**
> any v1StartRun(requestParameters: RoutinesV1StartRunRequest)

nnext accepts a start with 202 and the run\'s id; the Hub answers it as 200, since the page\'s API client reads no body from a 202.

### Example

```typescript
import {
    Routines,
    Configuration,
    StartBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let triggerId: string; // (default to undefined)
let startBody: StartBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1StartRun({
    routineId,
    triggerId,
    startBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1StartRunRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **startBody** | **StartBody**|  | |
| **routineId** | [**string**] |  | defaults to undefined|
| **triggerId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**any**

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

# **v1StopRun**
> any v1StopRun(requestParameters: RoutinesV1StopRunRequest)

nnext stops an open playbook run for an owner of the Routine by their own grant (204, a repeat as well): the run ends as stopped and cannot be retried, its agent takes no step after the one under way, and the asks it left open are withdrawn. 409 with nnext\'s words for a run that already ended or is no playbook\'s, and nnext\'s 404 for anyone but such an owner, passed on.

### Example

```typescript
import {
    Routines,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Routines(configuration);

let routineId: string; // (default to undefined)
let runId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1StopRun({
    routineId,
    runId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`RoutinesV1StopRunRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **routineId** | [**string**] |  | defaults to undefined|
| **runId** | [**string**] |  | defaults to undefined|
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

