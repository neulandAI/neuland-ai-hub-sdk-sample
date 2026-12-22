# neuland_hub_sdk.Routines

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_activate_routine**](Routines.md#v1_activate_routine) | **POST** /v1/routines | Activate a .routine.yaml, or a .routine.md onto a named agent
[**v1_arm_trigger**](Routines.md#v1_arm_trigger) | **PUT** /v1/routines/{routine_id}/triggers/{trigger_id}/arm | Arm a trigger
[**v1_decide_approval**](Routines.md#v1_decide_approval) | **POST** /v1/routines/approvals/{approval_id}/decision | Approve or reject an ask
[**v1_disarm_trigger**](Routines.md#v1_disarm_trigger) | **DELETE** /v1/routines/{routine_id}/triggers/{trigger_id}/arm | Disarm a trigger
[**v1_named_agents**](Routines.md#v1_named_agents) | **GET** /v1/routines/agents | The caller&#39;s named agents, which a playbook is activated onto
[**v1_pause_routine**](Routines.md#v1_pause_routine) | **POST** /v1/routines/{routine_id}/pause | Hold a Routine
[**v1_publish_version**](Routines.md#v1_publish_version) | **POST** /v1/routines/{routine_id}/versions | Publish a new version and make it live
[**v1_resume_routine**](Routines.md#v1_resume_routine) | **POST** /v1/routines/{routine_id}/resume | Resume a held Routine
[**v1_retire_routine**](Routines.md#v1_retire_routine) | **DELETE** /v1/routines/{routine_id} | Retire a Routine
[**v1_start_run**](Routines.md#v1_start_run) | **POST** /v1/routines/{routine_id}/triggers/{trigger_id}/runs | Run a Routine now
[**v1_stop_run**](Routines.md#v1_stop_run) | **POST** /v1/routines/{routine_id}/runs/{run_id}/stop | Stop an open run


# **v1_activate_routine**
> object v1_activate_routine(activate_body, cookie_name=cookie_name)

Activate a .routine.yaml, or a .routine.md onto a named agent

nnext's answer as it gave it: 201 `{routine_id, request_id, triggers_off}` (the
ask it opened to read the agent's playbooks, and the wakes nobody armed yet, each
null when there is none to name), 422 `{problems}`, or 409
`{routine_id}` when the user already has this definition's Routine (for a
playbook, the picked agent already holds one of its name), which takes it as a
new version instead (`publish_version`, which then keeps the chat). The Hub holds
the caller as owner; a new Routine keeps the space it came from, so its page can
lead back to that chat.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.models.activate_body import ActivateBody
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    activate_body = neuland_hub_sdk.ActivateBody() # ActivateBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Activate a .routine.yaml, or a .routine.md onto a named agent
        api_response = api_instance.v1_activate_routine(activate_body, cookie_name=cookie_name)
        print("The response of Routines->v1_activate_routine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_activate_routine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **activate_body** | [**ActivateBody**](ActivateBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_arm_trigger**
> object v1_arm_trigger(routine_id, trigger_id, cookie_name=cookie_name)

Arm a trigger

nnext arms it (204), which the Hub's copy shows at once, or asks the agent's owner
first: 202, or 409 for the same ask already open, each with the ask's
`request_id`, which the Hub keeps to tell the caller how it ends.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    trigger_id = 'trigger_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Arm a trigger
        api_response = api_instance.v1_arm_trigger(routine_id, trigger_id, cookie_name=cookie_name)
        print("The response of Routines->v1_arm_trigger:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_arm_trigger: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **trigger_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_decide_approval**
> object v1_decide_approval(approval_id, decision_body, cookie_name=cookie_name)

Approve or reject an ask

A named agent's ask, answered at the agent plane: the only approval nnext syncs.
One the Hub holds no copy of for the caller's tenant is a 404; an older gate's
approval (`routine.write` and the like) has nobody left to decide it, since nnext
removed its approvals service, so it is a 410 and nnext is not asked.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.models.decision_body import DecisionBody
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    approval_id = 'approval_id_example' # str | 
    decision_body = neuland_hub_sdk.DecisionBody() # DecisionBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Approve or reject an ask
        api_response = api_instance.v1_decide_approval(approval_id, decision_body, cookie_name=cookie_name)
        print("The response of Routines->v1_decide_approval:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_decide_approval: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **approval_id** | **str**|  | 
 **decision_body** | [**DecisionBody**](DecisionBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_disarm_trigger**
> object v1_disarm_trigger(routine_id, trigger_id, cookie_name=cookie_name)

Disarm a trigger

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    trigger_id = 'trigger_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Disarm a trigger
        api_response = api_instance.v1_disarm_trigger(routine_id, trigger_id, cookie_name=cookie_name)
        print("The response of Routines->v1_disarm_trigger:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_disarm_trigger: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **trigger_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_named_agents**
> object v1_named_agents(cookie_name=cookie_name)

The caller's named agents, which a playbook is activated onto

nnext's `GET /v1/agents` as it answered it: `{items}`, the caller's own named
agents, active and disabled (nnext makes a person's preset agent on their first
read, so only someone who may activate one asks). The activate picker offers the
active ones.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The caller's named agents, which a playbook is activated onto
        api_response = api_instance.v1_named_agents(cookie_name=cookie_name)
        print("The response of Routines->v1_named_agents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_named_agents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_pause_routine**
> object v1_pause_routine(routine_id, cookie_name=cookie_name)

Hold a Routine

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Hold a Routine
        api_response = api_instance.v1_pause_routine(routine_id, cookie_name=cookie_name)
        print("The response of Routines->v1_pause_routine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_pause_routine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_publish_version**
> object v1_publish_version(routine_id, version_body, cookie_name=cookie_name)

Publish a new version and make it live

A graph's version is published, then made live. A playbook's publish is its
agent's grantor's yes, so nnext makes it live itself, and a change to its walls
leaves its wakes off until they are armed again (`walls_changed`); the chat it came
from (`space_id`) becomes its source only once nnext took it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.models.version_body import VersionBody
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    version_body = neuland_hub_sdk.VersionBody() # VersionBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Publish a new version and make it live
        api_response = api_instance.v1_publish_version(routine_id, version_body, cookie_name=cookie_name)
        print("The response of Routines->v1_publish_version:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_publish_version: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **version_body** | [**VersionBody**](VersionBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_resume_routine**
> object v1_resume_routine(routine_id, cookie_name=cookie_name)

Resume a held Routine

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Resume a held Routine
        api_response = api_instance.v1_resume_routine(routine_id, cookie_name=cookie_name)
        print("The response of Routines->v1_resume_routine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_resume_routine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_retire_routine**
> object v1_retire_routine(routine_id, retire_routines=retire_routines, cookie_name=cookie_name)

Retire a Routine

nnext retires it for an owner; once it erased it (204, not a 202 still under way),
the Hub drops the routine's roles. A named agent is not deleted from the Hub (403):
its automations run on it, and nnext gives a person no second one. `retire_routines`
is what nnext asks for to delete an agent that still runs automations.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    retire_routines = False # bool |  (optional) (default to False)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Retire a Routine
        api_response = api_instance.v1_retire_routine(routine_id, retire_routines=retire_routines, cookie_name=cookie_name)
        print("The response of Routines->v1_retire_routine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_retire_routine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **retire_routines** | **bool**|  | [optional] [default to False]
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_start_run**
> object v1_start_run(routine_id, trigger_id, start_body, cookie_name=cookie_name)

Run a Routine now

nnext accepts a start with 202 and the run's id; the Hub answers it as 200,
since the page's API client reads no body from a 202.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.models.start_body import StartBody
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    trigger_id = 'trigger_id_example' # str | 
    start_body = neuland_hub_sdk.StartBody() # StartBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Run a Routine now
        api_response = api_instance.v1_start_run(routine_id, trigger_id, start_body, cookie_name=cookie_name)
        print("The response of Routines->v1_start_run:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_start_run: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **trigger_id** | **str**|  | 
 **start_body** | [**StartBody**](StartBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_stop_run**
> object v1_stop_run(routine_id, run_id, cookie_name=cookie_name)

Stop an open run

nnext stops an open playbook run for an owner of the Routine by their own grant
(204, a repeat as well): the run ends as stopped and cannot be retried, its agent
takes no step after the one under way, and the asks it left open are withdrawn. 409
with nnext's words for a run that already ended or is no playbook's, and nnext's 404
for anyone but such an owner, passed on.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.routines import Routines
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Routines(api_client)
    routine_id = 'routine_id_example' # str | 
    run_id = 'run_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Stop an open run
        api_response = api_instance.v1_stop_run(routine_id, run_id, cookie_name=cookie_name)
        print("The response of Routines->v1_stop_run:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Routines->v1_stop_run: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **routine_id** | **str**|  | 
 **run_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**object**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

