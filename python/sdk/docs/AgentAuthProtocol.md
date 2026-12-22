# neuland_hub_sdk.AgentAuthProtocol

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_answer**](AgentAuthProtocol.md#v1_answer) | **POST** /v1/agent-approvals/{user_code} | Answer an approval request
[**v1_creations**](AgentAuthProtocol.md#v1_creations) | **GET** /v1/agent-creations | What agents have created
[**v1_detail**](AgentAuthProtocol.md#v1_detail) | **GET** /v1/agent-approvals/{user_code} | What one approval request is asking for
[**v1_enable**](AgentAuthProtocol.md#v1_enable) | **POST** /v1/agent-hosts/enable | Turn on agent hosting for yourself
[**v1_link**](AgentAuthProtocol.md#v1_link) | **POST** /v1/agent-hosts/{public_id}/link | Link a host to yourself
[**v1_list_hosts**](AgentAuthProtocol.md#v1_list_hosts) | **GET** /v1/agent-hosts | Hosts registered in this tenant
[**v1_mine**](AgentAuthProtocol.md#v1_mine) | **GET** /v1/agents | Agents acting for you
[**v1_register_host**](AgentAuthProtocol.md#v1_register_host) | **POST** /v1/agent-hosts | Register a host&#39;s public key
[**v1_revoke_host_by_id**](AgentAuthProtocol.md#v1_revoke_host_by_id) | **POST** /v1/agent-hosts/{public_id}/revoke | Revoke a host and every agent under it
[**v1_revoke_mine**](AgentAuthProtocol.md#v1_revoke_mine) | **POST** /v1/agents/{agent_id}/revoke | Stop one of your agents
[**v1_tenant_agents**](AgentAuthProtocol.md#v1_tenant_agents) | **GET** /v1/agent-directory | The agents of the caller&#39;s tenant
[**v1_unlink**](AgentAuthProtocol.md#v1_unlink) | **POST** /v1/agent-hosts/{public_id}/unlink | Unlink a host from yourself
[**v1_waiting**](AgentAuthProtocol.md#v1_waiting) | **GET** /v1/agent-approvals | Approval requests waiting on the caller


# **v1_answer**
> Dict[str, object] v1_answer(user_code, cookie_name=cookie_name, request_body=request_body)

Answer an approval request

Approve some, all or none of an approval request as the session's user.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    user_code = 'user_code_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)
    request_body = None # Dict[str, object] |  (optional)

    try:
        # Answer an approval request
        api_response = api_instance.v1_answer(user_code, cookie_name=cookie_name, request_body=request_body)
        print("The response of AgentAuthProtocol->v1_answer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_answer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_code** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 
 **request_body** | [**Dict[str, object]**](object.md)|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_creations**
> List[Dict[str, object]] v1_creations(agent_id=agent_id, limit=limit, offset=offset, cookie_name=cookie_name)

What agents have created

List a page of what agents created for the caller, or the tenant with
MANAGE_AGENTS, newest first.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    agent_id = 'agent_id_example' # str |  (optional)
    limit = 200 # int |  (optional) (default to 200)
    offset = 0 # int |  (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # What agents have created
        api_response = api_instance.v1_creations(agent_id=agent_id, limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_creations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_creations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **agent_id** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 200]
 **offset** | **int**|  | [optional] [default to 0]
 **cookie_name** | **str**|  | [optional] 

### Return type

**List[Dict[str, object]]**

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

# **v1_detail**
> Dict[str, object] v1_detail(user_code, cookie_name=cookie_name)

What one approval request is asking for

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    user_code = 'user_code_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # What one approval request is asking for
        api_response = api_instance.v1_detail(user_code, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_detail:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_detail: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_code** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_enable**
> Dict[str, object] v1_enable(request_body, cookie_name=cookie_name)

Turn on agent hosting for yourself

Register a runtime's host key and link it to the caller in one call.
Idempotent per caller, name and key; a key once unlinked or revoked is refused.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    request_body = None # Dict[str, object] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Turn on agent hosting for yourself
        api_response = api_instance.v1_enable(request_body, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_enable:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_enable: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_body** | [**Dict[str, object]**](object.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_link**
> Dict[str, object] v1_link(public_id, cookie_name=cookie_name)

Link a host to yourself

Link a host to the caller so its agents act with the caller's authority.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Link a host to yourself
        api_response = api_instance.v1_link(public_id, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_link:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_link: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_list_hosts**
> List[Dict[str, object]] v1_list_hosts(cookie_name=cookie_name)

Hosts registered in this tenant

The tenant's hosts for whoever manages agents; anyone else's own hosts only.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Hosts registered in this tenant
        api_response = api_instance.v1_list_hosts(cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_list_hosts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_list_hosts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

**List[Dict[str, object]]**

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

# **v1_mine**
> List[Dict[str, object]] v1_mine(cookie_name=cookie_name)

Agents acting for you

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Agents acting for you
        api_response = api_instance.v1_mine(cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_mine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_mine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

**List[Dict[str, object]]**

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

# **v1_register_host**
> Dict[str, object] v1_register_host(request_body, cookie_name=cookie_name)

Register a host's public key

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    request_body = None # Dict[str, object] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Register a host's public key
        api_response = api_instance.v1_register_host(request_body, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_register_host:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_register_host: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_body** | [**Dict[str, object]**](object.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_revoke_host_by_id**
> Dict[str, object] v1_revoke_host_by_id(public_id, cookie_name=cookie_name)

Revoke a host and every agent under it

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Revoke a host and every agent under it
        api_response = api_instance.v1_revoke_host_by_id(public_id, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_revoke_host_by_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_revoke_host_by_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_revoke_mine**
> Dict[str, object] v1_revoke_mine(agent_id, cookie_name=cookie_name)

Stop one of your agents

Permanently revoke one of the caller's own agents and its object access.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    agent_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Stop one of your agents
        api_response = api_instance.v1_revoke_mine(agent_id, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_revoke_mine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_revoke_mine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **agent_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_tenant_agents**
> List[DirAgent] v1_tenant_agents(limit=limit, offset=offset, cookie_name=cookie_name)

The agents of the caller's tenant

One page of the caller's tenant's agents, newest first, with who answers for it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
from neuland_hub_sdk.models.dir_agent import DirAgent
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
    api_instance = AgentAuthProtocol(api_client)
    limit = 200 # int |  (optional) (default to 200)
    offset = 0 # int |  (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The agents of the caller's tenant
        api_response = api_instance.v1_tenant_agents(limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_tenant_agents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_tenant_agents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 200]
 **offset** | **int**|  | [optional] [default to 0]
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[DirAgent]**](DirAgent.md)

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

# **v1_unlink**
> Dict[str, object] v1_unlink(public_id, cookie_name=cookie_name)

Unlink a host from yourself

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    public_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Unlink a host from yourself
        api_response = api_instance.v1_unlink(public_id, cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_unlink:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_unlink: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **public_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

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

# **v1_waiting**
> List[Dict[str, object]] v1_waiting(cookie_name=cookie_name)

Approval requests waiting on the caller

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.agent_auth_protocol import AgentAuthProtocol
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
    api_instance = AgentAuthProtocol(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Approval requests waiting on the caller
        api_response = api_instance.v1_waiting(cookie_name=cookie_name)
        print("The response of AgentAuthProtocol->v1_waiting:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AgentAuthProtocol->v1_waiting: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

**List[Dict[str, object]]**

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

