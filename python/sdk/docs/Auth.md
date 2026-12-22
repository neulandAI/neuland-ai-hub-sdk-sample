# neuland_hub_sdk.Auth

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**auth_exchange_token**](Auth.md#auth_exchange_token) | **POST** /auth/exchange/token | Exchange for a service token
[**auth_get_entra_group**](Auth.md#auth_get_entra_group) | **GET** /auth/entra/groups/{group_id} | Get an Entra directory group
[**auth_get_entra_groups**](Auth.md#auth_get_entra_groups) | **GET** /auth/entra/groups | Get Entra group names
[**auth_login**](Auth.md#auth_login) | **POST** /auth/token | Log in, or redeem a device grant
[**auth_search_entra_groups**](Auth.md#auth_search_entra_groups) | **GET** /auth/entra/groups/search | Search Entra directory groups
[**auth_start_device_sign_in**](Auth.md#auth_start_device_sign_in) | **POST** /auth/device | Start a device sign-in


# **auth_exchange_token**
> str auth_exchange_token(app_id)

Exchange for a service token

Exchange the caller's token for a service token scoped to an AI application.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.auth import Auth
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
    api_instance = Auth(api_client)
    app_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | Public id of the AI application to scope the token to.

    try:
        # Exchange for a service token
        api_response = api_instance.auth_exchange_token(app_id)
        print("The response of Auth->auth_exchange_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Auth->auth_exchange_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **UUID**| Public id of the AI application to scope the token to. | 

### Return type

**str**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | No application exists with the given public id. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **auth_get_entra_group**
> EntraGroupOut auth_get_entra_group(group_id, cookie_name=cookie_name)

Get an Entra directory group

Resolve the Entra directory group a HUB group is bound to, with its connection.

### Example

* Api Key Authentication (APIKeyHeader):

```python
from uuid import UUID
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.auth import Auth
from neuland_hub_sdk.models.entra_group_out import EntraGroupOut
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
    api_instance = Auth(api_client)
    group_id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get an Entra directory group
        api_response = api_instance.auth_get_entra_group(group_id, cookie_name=cookie_name)
        print("The response of Auth->auth_get_entra_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Auth->auth_get_entra_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **UUID**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**EntraGroupOut**](EntraGroupOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Administrator privileges required, or no directory granted the group read: &#x60;detail.error&#x60; is &#x60;entra_groups_consent_required&#x60; and &#x60;detail.directories&#x60; lists each directory&#39;s status. |  -  |
**422** | No Entra directory to read: the tenant has no active Entra connection and the caller did not sign in with Entra (&#x60;detail.error&#x60; is &#x60;entra_no_directory&#x60;). |  -  |
**502** | A directory that was needed could not be reached (&#x60;detail.error&#x60; is &#x60;entra_groups_unavailable&#x60;). |  -  |
**404** | Every directory answered and none has the group (&#x60;detail.error&#x60; is &#x60;entra_group_not_found&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **auth_get_entra_groups**
> Dict[str, ResponseAuthGetEntraGroupsValue] auth_get_entra_groups(cookie_name=cookie_name)

Get Entra group names

Resolve Azure Entra group display names for the current user's groups.

Empty for a user who did not sign in with Entra.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.auth import Auth
from neuland_hub_sdk.models.response_auth_get_entra_groups_value import ResponseAuthGetEntraGroupsValue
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
    api_instance = Auth(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get Entra group names
        api_response = api_instance.auth_get_entra_groups(cookie_name=cookie_name)
        print("The response of Auth->auth_get_entra_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Auth->auth_get_entra_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**Dict[str, ResponseAuthGetEntraGroupsValue]**](ResponseAuthGetEntraGroupsValue.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **auth_login**
> DeviceTokenOut auth_login(user_agent=user_agent, x_forwarded_for=x_forwarded_for, session_id=session_id, grant_type=grant_type, username=username, password=password, device_code=device_code, refresh_token=refresh_token, client_id=client_id)

Log in, or redeem a device grant

The OAuth 2.0 token endpoint. The web app logs in with the password grant. A
device client, such as the Office pane, redeems an approved device code here
(RFC 8628) and renews its one-hour token with the refresh grant.

### Example


```python
import neuland_hub_sdk
from neuland_hub_sdk.api.auth import Auth
from neuland_hub_sdk.models.device_token_out import DeviceTokenOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Auth(api_client)
    user_agent = 'user_agent_example' # str |  (optional)
    x_forwarded_for = 'x_forwarded_for_example' # str |  (optional)
    session_id = 56 # int |  (optional)
    grant_type = 'grant_type_example' # str |  (optional)
    username = 'username_example' # str |  (optional)
    password = 'password_example' # str |  (optional)
    device_code = 'device_code_example' # str |  (optional)
    refresh_token = 'refresh_token_example' # str |  (optional)
    client_id = 'client_id_example' # str |  (optional)

    try:
        # Log in, or redeem a device grant
        api_response = api_instance.auth_login(user_agent=user_agent, x_forwarded_for=x_forwarded_for, session_id=session_id, grant_type=grant_type, username=username, password=password, device_code=device_code, refresh_token=refresh_token, client_id=client_id)
        print("The response of Auth->auth_login:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Auth->auth_login: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **user_agent** | **str**|  | [optional] 
 **x_forwarded_for** | **str**|  | [optional] 
 **session_id** | **int**|  | [optional] 
 **grant_type** | **str**|  | [optional] 
 **username** | **str**|  | [optional] 
 **password** | **str**|  | [optional] 
 **device_code** | **str**|  | [optional] 
 **refresh_token** | **str**|  | [optional] 
 **client_id** | **str**|  | [optional] 

### Return type

[**DeviceTokenOut**](DeviceTokenOut.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | A device-code or refresh grant was refused, or the grant type is unknown. &#x60;detail.error&#x60; is the RFC 6749 or RFC 8628 code: &#x60;authorization_pending&#x60;, &#x60;slow_down&#x60;, &#x60;access_denied&#x60;, &#x60;expired_token&#x60;, &#x60;invalid_grant&#x60;, &#x60;invalid_client&#x60; or &#x60;unsupported_grant_type&#x60;. |  -  |
**401** | Invalid email or password. |  -  |
**422** | The password grant needs a username and a password. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **auth_search_entra_groups**
> EntraGroupSearchOut auth_search_entra_groups(q=q, cursor=cursor, cookie_name=cookie_name)

Search Entra directory groups

Search/browse the groups of all of the tenant's Entra directories for binding to a HUB group.

Each active Entra connection is read with an app-only token (application
permission Group.Read.All); the caller's own directory falls back to their
sign-in. A directory that cannot be read is reported in `directories`.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.auth import Auth
from neuland_hub_sdk.models.entra_group_search_out import EntraGroupSearchOut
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
    api_instance = Auth(api_client)
    q = 'q_example' # str | Name/description search; empty browses alphabetically (optional)
    cursor = 'cursor_example' # str | Page cursor from a prior response's `next` (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Search Entra directory groups
        api_response = api_instance.auth_search_entra_groups(q=q, cursor=cursor, cookie_name=cookie_name)
        print("The response of Auth->auth_search_entra_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Auth->auth_search_entra_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Name/description search; empty browses alphabetically | [optional] 
 **cursor** | **str**| Page cursor from a prior response&#39;s &#x60;next&#x60; | [optional] 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**EntraGroupSearchOut**](EntraGroupSearchOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | Invalid page cursor. |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Administrator privileges required, or no directory granted the group read: &#x60;detail.error&#x60; is &#x60;entra_groups_consent_required&#x60; and &#x60;detail.directories&#x60; lists each directory&#39;s status. |  -  |
**422** | No Entra directory to read: the tenant has no active Entra connection and the caller did not sign in with Entra (&#x60;detail.error&#x60; is &#x60;entra_no_directory&#x60;). |  -  |
**502** | A directory that was needed could not be reached (&#x60;detail.error&#x60; is &#x60;entra_groups_unavailable&#x60;). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **auth_start_device_sign_in**
> DeviceAuthorizationOut auth_start_device_sign_in(client_id, platform=platform, installation_id=installation_id, client_version=client_version)

Start a device sign-in

RFC 8628 device authorization request. Needs no credential: the grant gives
nothing until a signed-in person approves its user code.

### Example


```python
import neuland_hub_sdk
from neuland_hub_sdk.api.auth import Auth
from neuland_hub_sdk.models.device_authorization_out import DeviceAuthorizationOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Auth(api_client)
    client_id = 'client_id_example' # str | The device client, such as `excel`.
    platform = 'platform_example' # str |  (optional)
    installation_id = 'installation_id_example' # str |  (optional)
    client_version = 'client_version_example' # str |  (optional)

    try:
        # Start a device sign-in
        api_response = api_instance.auth_start_device_sign_in(client_id, platform=platform, installation_id=installation_id, client_version=client_version)
        print("The response of Auth->auth_start_device_sign_in:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Auth->auth_start_device_sign_in: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **client_id** | **str**| The device client, such as &#x60;excel&#x60;. | 
 **platform** | **str**|  | [optional] 
 **installation_id** | **str**|  | [optional] 
 **client_version** | **str**|  | [optional] 

### Return type

[**DeviceAuthorizationOut**](DeviceAuthorizationOut.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**400** | The client may not sign in with a device code (&#x60;invalid_client&#x60;), or a field is malformed (&#x60;invalid_request&#x60;). |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

