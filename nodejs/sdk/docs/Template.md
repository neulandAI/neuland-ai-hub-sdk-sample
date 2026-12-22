# Template

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**templatesCreate**](#templatescreate) | **POST** /templates/ | Create an email template|
|[**templatesDelete**](#templatesdelete) | **DELETE** /templates/{template_id} | Delete an email template|
|[**templatesGetEmailCatalog**](#templatesgetemailcatalog) | **GET** /templates/email-catalog | List customizable emails and their variables|
|[**templatesSendTest**](#templatessendtest) | **POST** /templates/{template_id}/test-send | Send a test email of a template|
|[**templatesUpdate**](#templatesupdate) | **PATCH** /templates/{template_id} | Update an email template|

# **templatesCreate**
> TemplateOut templatesCreate(requestParameters: TemplateTemplatesCreateRequest)

Create a new email template for the current user\'s tenant.

### Example

```typescript
import {
    Template,
    Configuration,
    TemplateIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Template(configuration);

let templateIn: TemplateIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.templatesCreate({
    templateIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TemplateTemplatesCreateRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **templateIn** | **TemplateIn**|  | |
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TemplateOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templatesDelete**
> templatesDelete(requestParameters: TemplateTemplatesDeleteRequest)

Delete an email template.

### Example

```typescript
import {
    Template,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Template(configuration);

let templateId: string; //Public id of the template to delete. (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.templatesDelete({
    templateId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TemplateTemplatesDeleteRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **templateId** | [**string**] | Public id of the template to delete. | defaults to undefined|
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
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**404** | No email template exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templatesGetEmailCatalog**
> EmailCatalogOut templatesGetEmailCatalog(requestParameters: TemplateTemplatesGetEmailCatalogRequest = {})

Return the email catalog the authoring UI needs.

### Example

```typescript
import {
    Template,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Template(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.templatesGetEmailCatalog({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TemplateTemplatesGetEmailCatalogRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**EmailCatalogOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templatesSendTest**
> TestSendOut templatesSendTest(requestParameters: TemplateTemplatesSendTestRequest)

Send the template, drafts too, with its variables\' examples, rendered as a live send renders it.

### Example

```typescript
import {
    Template,
    Configuration,
    TestSendIn
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Template(configuration);

let templateId: string; //Public id of the template to send. (default to undefined)
let testSendIn: TestSendIn; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.templatesSendTest({
    templateId,
    testSendIn,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TemplateTemplatesSendTestRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **testSendIn** | **TestSendIn**|  | |
| **templateId** | [**string**] | Public id of the template to send. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TestSendOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**404** | No email template exists with the given id. |  -  |
|**422** | The template cannot be rendered with example values. |  -  |
|**502** | The mail server did not accept the email. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templatesUpdate**
> TemplateOut templatesUpdate(requestParameters: TemplateTemplatesUpdateRequest)

Update an existing email template.

### Example

```typescript
import {
    Template,
    Configuration,
    TemplateUpdate
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Template(configuration);

let templateId: string; //Public id of the template to update. (default to undefined)
let templateUpdate: TemplateUpdate; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.templatesUpdate({
    templateId,
    templateUpdate,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`TemplateTemplatesUpdateRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **templateUpdate** | **TemplateUpdate**|  | |
| **templateId** | [**string**] | Public id of the template to update. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TemplateOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Admin privileges required. |  -  |
|**404** | No email template exists with the given id. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

