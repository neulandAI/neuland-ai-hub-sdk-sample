# neuland_hub_sdk.CompanyTemplate

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**companytemplates_list_company_templates**](CompanyTemplate.md#companytemplates_list_company_templates) | **GET** /company-templates | List the organization&#39;s company templates
[**companytemplates_read_company_template_notes**](CompanyTemplate.md#companytemplates_read_company_template_notes) | **GET** /company-templates/{file_type}/notes | The house style published with a company template
[**companytemplates_read_company_template_preview**](CompanyTemplate.md#companytemplates_read_company_template_preview) | **GET** /company-templates/{file_type}/preview | One sample slide or page of a company template
[**companytemplates_remove_company_template**](CompanyTemplate.md#companytemplates_remove_company_template) | **POST** /company-templates/{file_type}/removal | Remove a company template
[**companytemplates_set_up_company_template**](CompanyTemplate.md#companytemplates_set_up_company_template) | **POST** /company-templates/{file_type}/setup | Set up or replace a company template


# **companytemplates_list_company_templates**
> List[CompanyTemplateOut] companytemplates_list_company_templates(cookie_name=cookie_name)

List the organization's company templates

One entry per file type, with the template the organization has for it.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.company_template import CompanyTemplate
from neuland_hub_sdk.models.company_template_out import CompanyTemplateOut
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
    api_instance = CompanyTemplate(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the organization's company templates
        api_response = api_instance.companytemplates_list_company_templates(cookie_name=cookie_name)
        print("The response of CompanyTemplate->companytemplates_list_company_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompanyTemplate->companytemplates_list_company_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**List[CompanyTemplateOut]**](CompanyTemplateOut.md)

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

# **companytemplates_read_company_template_notes**
> TemplateNotesOut companytemplates_read_company_template_notes(file_type, cookie_name=cookie_name)

The house style published with a company template

nnext keeps the notes, in the skill it publishes for the organization.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.company_template import CompanyTemplate
from neuland_hub_sdk.models.template_notes_out import TemplateNotesOut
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
    api_instance = CompanyTemplate(api_client)
    file_type = 'file_type_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # The house style published with a company template
        api_response = api_instance.companytemplates_read_company_template_notes(file_type, cookie_name=cookie_name)
        print("The response of CompanyTemplate->companytemplates_read_company_template_notes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompanyTemplate->companytemplates_read_company_template_notes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_type** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TemplateNotesOut**](TemplateNotesOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**502** | nnext could not be reached. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **companytemplates_read_company_template_preview**
> bytes companytemplates_read_company_template_preview(file_type, version, path, cookie_name=cookie_name)

One sample slide or page of a company template

The image at `path`, one of the template's `previews`.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.company_template import CompanyTemplate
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
    api_instance = CompanyTemplate(api_client)
    file_type = 'file_type_example' # str | 
    version = 'version_example' # str | 
    path = 'path_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # One sample slide or page of a company template
        api_response = api_instance.companytemplates_read_company_template_preview(file_type, version, path, cookie_name=cookie_name)
        print("The response of CompanyTemplate->companytemplates_read_company_template_preview:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompanyTemplate->companytemplates_read_company_template_preview: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_type** | **str**|  | 
 **version** | **str**|  | 
 **path** | **str**|  | 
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
**404** | Not a preview image of the template&#39;s current version. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **companytemplates_remove_company_template**
> TemplateChatOut companytemplates_remove_company_template(file_type, cookie_name=cookie_name)

Remove a company template

Start a chat that withdraws the template once the person approves.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.company_template import CompanyTemplate
from neuland_hub_sdk.models.template_chat_out import TemplateChatOut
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
    api_instance = CompanyTemplate(api_client)
    file_type = 'file_type_example' # str | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Remove a company template
        api_response = api_instance.companytemplates_remove_company_template(file_type, cookie_name=cookie_name)
        print("The response of CompanyTemplate->companytemplates_remove_company_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompanyTemplate->companytemplates_remove_company_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_type** | **str**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TemplateChatOut**](TemplateChatOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Not allowed to change the organization&#39;s branding, or usage budget exceeded. |  -  |
**409** | Company templates are not available to the organization. |  -  |
**404** | The organization has no template for this file type. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **companytemplates_set_up_company_template**
> TemplateChatOut companytemplates_set_up_company_template(file_type, files, cookie_name=cookie_name)

Set up or replace a company template

Start a chat that builds the template from `files` and publishes it once the
person approves. Until then the organization's current template stays.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.company_template import CompanyTemplate
from neuland_hub_sdk.models.template_chat_out import TemplateChatOut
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
    api_instance = CompanyTemplate(api_client)
    file_type = 'file_type_example' # str | 
    files = None # List[bytes] | 
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Set up or replace a company template
        api_response = api_instance.companytemplates_set_up_company_template(file_type, files, cookie_name=cookie_name)
        print("The response of CompanyTemplate->companytemplates_set_up_company_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CompanyTemplate->companytemplates_set_up_company_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **file_type** | **str**|  | 
 **files** | **List[bytes]**|  | 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**TemplateChatOut**](TemplateChatOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**403** | Not allowed to change the organization&#39;s branding, or usage budget exceeded. |  -  |
**409** | Company templates are not available to the organization. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

