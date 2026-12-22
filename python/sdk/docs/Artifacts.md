# neuland_hub_sdk.Artifacts

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_artifact_access**](Artifacts.md#v1_artifact_access) | **GET** /v1/artifacts/{artifact_id}/access | Who an artifact is shared with
[**v1_artifact_grantee_candidates**](Artifacts.md#v1_artifact_grantee_candidates) | **GET** /v1/artifacts/grantee-candidates | Who an artifact can be shared with: the tenant&#39;s users, groups and the tenant
[**v1_grant_artifact_access**](Artifacts.md#v1_grant_artifact_access) | **PUT** /v1/artifacts/{artifact_id}/access/{grantee_id} | Share an artifact with a user, a group or the whole tenant
[**v1_list_artifact_versions**](Artifacts.md#v1_list_artifact_versions) | **GET** /v1/artifacts/{artifact_id}/versions | Every publication of an artifact
[**v1_list_artifacts**](Artifacts.md#v1_list_artifacts) | **GET** /v1/artifacts | Artifacts the caller can read; &#x60;space_id&#x60; narrows to one chat
[**v1_list_my_artifacts**](Artifacts.md#v1_list_my_artifacts) | **GET** /v1/artifacts/mine | What the caller has published
[**v1_list_shared_artifacts**](Artifacts.md#v1_list_shared_artifacts) | **GET** /v1/artifacts/shared | Artifacts somebody else shared with the caller
[**v1_preview_artifact**](Artifacts.md#v1_preview_artifact) | **GET** /v1/artifacts/{artifact_id}/{version_id}/preview | A published office file as the PDF its chat shows
[**v1_publish_artifact**](Artifacts.md#v1_publish_artifact) | **POST** /v1/spaces/{space_id}/artifacts | Publish a workspace file into Hub storage
[**v1_read_artifact**](Artifacts.md#v1_read_artifact) | **GET** /v1/artifacts/{artifact_id}/{version_id}/content | A published version&#39;s bytes
[**v1_rename_artifact**](Artifacts.md#v1_rename_artifact) | **PATCH** /v1/artifacts/{artifact_id}/title | Name an artifact
[**v1_revoke_artifact_access**](Artifacts.md#v1_revoke_artifact_access) | **DELETE** /v1/artifacts/{artifact_id}/access/{grantee_id} | Un-share an artifact from one grantee
[**v1_revoke_artifact_lineage**](Artifacts.md#v1_revoke_artifact_lineage) | **DELETE** /v1/artifacts/{artifact_id} | Take an artifact down, every version of it


# **v1_artifact_access**
> Dict[str, object] v1_artifact_access(artifact_id, cookie_name=cookie_name)

Who an artifact is shared with

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Who an artifact is shared with
        api_response = api_instance.v1_artifact_access(artifact_id, cookie_name=cookie_name)
        print("The response of Artifacts->v1_artifact_access:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_artifact_access: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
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

# **v1_artifact_grantee_candidates**
> List[GranteeCandidate] v1_artifact_grantee_candidates(q=q, cookie_name=cookie_name)

Who an artifact can be shared with: the tenant's users, groups and the tenant

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
from neuland_hub_sdk.models.grantee_candidate import GranteeCandidate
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
    api_instance = Artifacts(api_client)
    q = '' # str |  (optional) (default to '')
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Who an artifact can be shared with: the tenant's users, groups and the tenant
        api_response = api_instance.v1_artifact_grantee_candidates(q=q, cookie_name=cookie_name)
        print("The response of Artifacts->v1_artifact_grantee_candidates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_artifact_grantee_candidates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**|  | [optional] [default to &#39;&#39;]
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[GranteeCandidate]**](GranteeCandidate.md)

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

# **v1_grant_artifact_access**
> v1_grant_artifact_access(artifact_id, grantee_id, grant_body, cookie_name=cookie_name)

Share an artifact with a user, a group or the whole tenant

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
from neuland_hub_sdk.models.grant_body import GrantBody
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    grantee_id = 'grantee_id_example' # str | 
    grant_body = neuland_hub_sdk.GrantBody() # GrantBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Share an artifact with a user, a group or the whole tenant
        api_instance.v1_grant_artifact_access(artifact_id, grantee_id, grant_body, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Artifacts->v1_grant_artifact_access: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
 **grantee_id** | **str**|  | 
 **grant_body** | [**GrantBody**](GrantBody.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_list_artifact_versions**
> Dict[str, object] v1_list_artifact_versions(artifact_id, cookie_name=cookie_name)

Every publication of an artifact

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Every publication of an artifact
        api_response = api_instance.v1_list_artifact_versions(artifact_id, cookie_name=cookie_name)
        print("The response of Artifacts->v1_list_artifact_versions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_list_artifact_versions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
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

# **v1_list_artifacts**
> Dict[str, object] v1_list_artifacts(space_id=space_id, limit=limit, offset=offset, cookie_name=cookie_name)

Artifacts the caller can read; `space_id` narrows to one chat

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    space_id = 'space_id_example' # str |  (optional)
    limit = 200 # int |  (optional) (default to 200)
    offset = 0 # int |  (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Artifacts the caller can read; `space_id` narrows to one chat
        api_response = api_instance.v1_list_artifacts(space_id=space_id, limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of Artifacts->v1_list_artifacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_list_artifacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 200]
 **offset** | **int**|  | [optional] [default to 0]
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

# **v1_list_my_artifacts**
> Dict[str, object] v1_list_my_artifacts(limit=limit, offset=offset, cookie_name=cookie_name)

What the caller has published

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    limit = 100 # int |  (optional) (default to 100)
    offset = 0 # int |  (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # What the caller has published
        api_response = api_instance.v1_list_my_artifacts(limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of Artifacts->v1_list_my_artifacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_list_my_artifacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 100]
 **offset** | **int**|  | [optional] [default to 0]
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

# **v1_list_shared_artifacts**
> Dict[str, object] v1_list_shared_artifacts(limit=limit, offset=offset, cookie_name=cookie_name)

Artifacts somebody else shared with the caller

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    limit = 100 # int |  (optional) (default to 100)
    offset = 0 # int |  (optional) (default to 0)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Artifacts somebody else shared with the caller
        api_response = api_instance.v1_list_shared_artifacts(limit=limit, offset=offset, cookie_name=cookie_name)
        print("The response of Artifacts->v1_list_shared_artifacts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_list_shared_artifacts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**|  | [optional] [default to 100]
 **offset** | **int**|  | [optional] [default to 0]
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

# **v1_preview_artifact**
> bytes v1_preview_artifact(artifact_id, version_id, cookie_name=cookie_name)

A published office file as the PDF its chat shows

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    version_id = 'version_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # A published office file as the PDF its chat shows
        api_response = api_instance.v1_preview_artifact(artifact_id, version_id, cookie_name=cookie_name)
        print("The response of Artifacts->v1_preview_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_preview_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
 **version_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**bytes**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_publish_artifact**
> Dict[str, object] v1_publish_artifact(space_id, publish_body, cookie_name=cookie_name)

Publish a workspace file into Hub storage

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
from neuland_hub_sdk.models.publish_body import PublishBody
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
    api_instance = Artifacts(api_client)
    space_id = 'space_id_example' # str | `sp-` and 32 lowercase hex characters. A chat's space is `sp-` and the chat's public id without its dashes; the chat's public id itself (a UUID) is accepted in its place.
    publish_body = neuland_hub_sdk.PublishBody() # PublishBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Publish a workspace file into Hub storage
        api_response = api_instance.v1_publish_artifact(space_id, publish_body, cookie_name=cookie_name)
        print("The response of Artifacts->v1_publish_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_publish_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **space_id** | **str**| &#x60;sp-&#x60; and 32 lowercase hex characters. A chat&#39;s space is &#x60;sp-&#x60; and the chat&#39;s public id without its dashes; the chat&#39;s public id itself (a UUID) is accepted in its place. | 
 **publish_body** | [**PublishBody**](PublishBody.md)|  | 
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
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_read_artifact**
> bytes v1_read_artifact(artifact_id, version_id, cookie_name=cookie_name)

A published version's bytes

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    version_id = 'version_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # A published version's bytes
        api_response = api_instance.v1_read_artifact(artifact_id, version_id, cookie_name=cookie_name)
        print("The response of Artifacts->v1_read_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_read_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
 **version_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

**bytes**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_rename_artifact**
> Dict[str, object] v1_rename_artifact(artifact_id, rename_body, cookie_name=cookie_name)

Name an artifact

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
from neuland_hub_sdk.models.rename_body import RenameBody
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    rename_body = neuland_hub_sdk.RenameBody() # RenameBody | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Name an artifact
        api_response = api_instance.v1_rename_artifact(artifact_id, rename_body, cookie_name=cookie_name)
        print("The response of Artifacts->v1_rename_artifact:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Artifacts->v1_rename_artifact: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
 **rename_body** | [**RenameBody**](RenameBody.md)|  | 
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

# **v1_revoke_artifact_access**
> v1_revoke_artifact_access(artifact_id, grantee_id, grantee_type, cookie_name=cookie_name)

Un-share an artifact from one grantee

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    grantee_id = 'grantee_id_example' # str | 
    grantee_type = 'grantee_type_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Un-share an artifact from one grantee
        api_instance.v1_revoke_artifact_access(artifact_id, grantee_id, grantee_type, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Artifacts->v1_revoke_artifact_access: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
 **grantee_id** | **str**|  | 
 **grantee_type** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_revoke_artifact_lineage**
> v1_revoke_artifact_lineage(artifact_id, cookie_name=cookie_name)

Take an artifact down, every version of it

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.artifacts import Artifacts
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
    api_instance = Artifacts(api_client)
    artifact_id = 'artifact_id_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Take an artifact down, every version of it
        api_instance.v1_revoke_artifact_lineage(artifact_id, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Artifacts->v1_revoke_artifact_lineage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **artifact_id** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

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
**204** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

