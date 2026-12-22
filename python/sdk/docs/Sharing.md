# neuland_hub_sdk.Sharing

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_list_grants**](Sharing.md#v1_list_grants) | **GET** /v1/share/{object_type}/{object_id}/grants | List an object&#39;s grants
[**v1_share_object**](Sharing.md#v1_share_object) | **PUT** /v1/share/{object_type}/{object_id}/grants | Share an object
[**v1_shareable_types**](Sharing.md#v1_shareable_types) | **GET** /v1/share/types | The types that can be shared
[**v1_unshare_object**](Sharing.md#v1_unshare_object) | **DELETE** /v1/share/{object_type}/{object_id}/grants | Stop sharing an object


# **v1_list_grants**
> List[GrantOut] v1_list_grants(object_type, object_id, cookie_name=cookie_name)

List an object's grants

Every DIRECT grant, for whoever may share the object. Inherited access is not
listed.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.sharing import Sharing
from neuland_hub_sdk.models.grant_out import GrantOut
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
    api_instance = Sharing(api_client)
    object_type = 'object_type_example' # str | One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow.
    object_id = 'object_id_example' # str | Public id (UUID) of the object; the internal integer id is still accepted.
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List an object's grants
        api_response = api_instance.v1_list_grants(object_type, object_id, cookie_name=cookie_name)
        print("The response of Sharing->v1_list_grants:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Sharing->v1_list_grants: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_type** | **str**| One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. | 
 **object_id** | **str**| Public id (UUID) of the object; the internal integer id is still accepted. | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[GrantOut]**](GrantOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**403** | Caller may not share the object. |  -  |
**404** | No such object, or not shareable. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_share_object**
> GrantOut v1_share_object(object_type, object_id, grant_in, cookie_name=cookie_name)

Share an object

Give a user or group a tier. Replaces any tier already held.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.sharing import Sharing
from neuland_hub_sdk.models.grant_in import GrantIn
from neuland_hub_sdk.models.grant_out import GrantOut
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
    api_instance = Sharing(api_client)
    object_type = 'object_type_example' # str | One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow.
    object_id = 'object_id_example' # str | Public id (UUID) of the object; the internal integer id is still accepted.
    grant_in = neuland_hub_sdk.GrantIn() # GrantIn | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Share an object
        api_response = api_instance.v1_share_object(object_type, object_id, grant_in, cookie_name=cookie_name)
        print("The response of Sharing->v1_share_object:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Sharing->v1_share_object: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_type** | **str**| One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. | 
 **object_id** | **str**| Public id (UUID) of the object; the internal integer id is still accepted. | 
 **grant_in** | [**GrantIn**](GrantIn.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**GrantOut**](GrantOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**403** | The caller may not share the object, or an editor touched an owner&#39;s access (on an artifact, also granted editor or touched an editor&#39;s access). |  -  |
**404** | No such object, or no such grantee in its tenant. |  -  |
**422** | Role is not grantable, the grantee already owns it, or the grant would demote the object&#39;s last owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_shareable_types**
> List[ShareableTypeOut] v1_shareable_types(cookie_name=cookie_name)

The types that can be shared

Every type the sharing routes give access to.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.sharing import Sharing
from neuland_hub_sdk.models.shareable_type_out import ShareableTypeOut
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
    api_instance = Sharing(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The types that can be shared
        api_response = api_instance.v1_shareable_types(cookie_name=cookie_name)
        print("The response of Sharing->v1_shareable_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Sharing->v1_shareable_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[ShareableTypeOut]**](ShareableTypeOut.md)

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

# **v1_unshare_object**
> v1_unshare_object(object_type, object_id, subject_ref, cookie_name=cookie_name)

Stop sharing an object

Remove every tier a user or group holds, for whoever may share the object.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.sharing import Sharing
from neuland_hub_sdk.models.subject_ref import SubjectRef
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
    api_instance = Sharing(api_client)
    object_type = 'object_type_example' # str | One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow.
    object_id = 'object_id_example' # str | Public id (UUID) of the object; the internal integer id is still accepted.
    subject_ref = neuland_hub_sdk.SubjectRef() # SubjectRef | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Stop sharing an object
        api_instance.v1_unshare_object(object_type, object_id, subject_ref, cookie_name=cookie_name)
    except Exception as e:
        print("Exception when calling Sharing->v1_unshare_object: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_type** | **str**| One of: app, artifact, assistant, chat, collection, custom_connector, library, project, prompt, routine, space, workflow. | 
 **object_id** | **str**| Public id (UUID) of the object; the internal integer id is still accepted. | 
 **subject_ref** | [**SubjectRef**](SubjectRef.md)|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: Not defined

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | Successful Response |  -  |
**403** | The caller may not share the object, or an editor touched an owner&#39;s access (on an artifact, also granted editor or touched an editor&#39;s access). |  -  |
**404** | No such object, or no such grantee in its tenant. |  -  |
**422** | The subject is the object&#39;s last owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

