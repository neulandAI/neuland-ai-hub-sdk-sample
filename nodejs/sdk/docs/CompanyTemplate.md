# CompanyTemplate

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**companytemplatesListCompanyTemplates**](#companytemplateslistcompanytemplates) | **GET** /company-templates | List the organization\&#39;s company templates|
|[**companytemplatesReadCompanyTemplateNotes**](#companytemplatesreadcompanytemplatenotes) | **GET** /company-templates/{file_type}/notes | The house style published with a company template|
|[**companytemplatesReadCompanyTemplatePreview**](#companytemplatesreadcompanytemplatepreview) | **GET** /company-templates/{file_type}/preview | One sample slide or page of a company template|
|[**companytemplatesRemoveCompanyTemplate**](#companytemplatesremovecompanytemplate) | **POST** /company-templates/{file_type}/removal | Remove a company template|
|[**companytemplatesSetUpCompanyTemplate**](#companytemplatessetupcompanytemplate) | **POST** /company-templates/{file_type}/setup | Set up or replace a company template|

# **companytemplatesListCompanyTemplates**
> Array<CompanyTemplateOut> companytemplatesListCompanyTemplates(requestParameters: CompanyTemplateCompanytemplatesListCompanyTemplatesRequest = {})

One entry per file type, with the template the organization has for it.

### Example

```typescript
import {
    CompanyTemplate,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CompanyTemplate(configuration);

let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.companytemplatesListCompanyTemplates({
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CompanyTemplateCompanytemplatesListCompanyTemplatesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<CompanyTemplateOut>**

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

# **companytemplatesReadCompanyTemplateNotes**
> TemplateNotesOut companytemplatesReadCompanyTemplateNotes(requestParameters: CompanyTemplateCompanytemplatesReadCompanyTemplateNotesRequest)

nnext keeps the notes, in the skill it publishes for the organization.

### Example

```typescript
import {
    CompanyTemplate,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CompanyTemplate(configuration);

let fileType: 'presentation' | 'document' | 'workbook'; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.companytemplatesReadCompanyTemplateNotes({
    fileType,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CompanyTemplateCompanytemplatesReadCompanyTemplateNotesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **fileType** | [**&#39;presentation&#39; | &#39;document&#39; | &#39;workbook&#39;**]**Array<&#39;presentation&#39; &#124; &#39;document&#39; &#124; &#39;workbook&#39;>** |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TemplateNotesOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**502** | nnext could not be reached. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **companytemplatesReadCompanyTemplatePreview**
> companytemplatesReadCompanyTemplatePreview(requestParameters: CompanyTemplateCompanytemplatesReadCompanyTemplatePreviewRequest)

The image at `path`, one of the template\'s `previews`.

### Example

```typescript
import {
    CompanyTemplate,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CompanyTemplate(configuration);

let fileType: 'presentation' | 'document' | 'workbook'; // (default to undefined)
let version: string; // (default to undefined)
let path: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.companytemplatesReadCompanyTemplatePreview({
    fileType,
    version,
    path,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CompanyTemplateCompanytemplatesReadCompanyTemplatePreviewRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **fileType** | [**&#39;presentation&#39; | &#39;document&#39; | &#39;workbook&#39;**]**Array<&#39;presentation&#39; &#124; &#39;document&#39; &#124; &#39;workbook&#39;>** |  | defaults to undefined|
| **version** | [**string**] |  | defaults to undefined|
| **path** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

void (empty response body)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: image/png, image/jpeg, application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**404** | Not a preview image of the template\&#39;s current version. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **companytemplatesRemoveCompanyTemplate**
> TemplateChatOut companytemplatesRemoveCompanyTemplate(requestParameters: CompanyTemplateCompanytemplatesRemoveCompanyTemplateRequest)

Start a chat that withdraws the template once the person approves.

### Example

```typescript
import {
    CompanyTemplate,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CompanyTemplate(configuration);

let fileType: 'presentation' | 'document' | 'workbook'; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.companytemplatesRemoveCompanyTemplate({
    fileType,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CompanyTemplateCompanytemplatesRemoveCompanyTemplateRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **fileType** | [**&#39;presentation&#39; | &#39;document&#39; | &#39;workbook&#39;**]**Array<&#39;presentation&#39; &#124; &#39;document&#39; &#124; &#39;workbook&#39;>** |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TemplateChatOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Not allowed to change the organization\&#39;s branding, or usage budget exceeded. |  -  |
|**409** | Company templates are not available to the organization. |  -  |
|**404** | The organization has no template for this file type. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **companytemplatesSetUpCompanyTemplate**
> TemplateChatOut companytemplatesSetUpCompanyTemplate(requestParameters: CompanyTemplateCompanytemplatesSetUpCompanyTemplateRequest)

Start a chat that builds the template from `files` and publishes it once the person approves. Until then the organization\'s current template stays.

### Example

```typescript
import {
    CompanyTemplate,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new CompanyTemplate(configuration);

let fileType: 'presentation' | 'document' | 'workbook'; // (default to undefined)
let files: Array<File>; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.companytemplatesSetUpCompanyTemplate({
    fileType,
    files,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`CompanyTemplateCompanytemplatesSetUpCompanyTemplateRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **fileType** | [**&#39;presentation&#39; | &#39;document&#39; | &#39;workbook&#39;**]**Array<&#39;presentation&#39; &#124; &#39;document&#39; &#124; &#39;workbook&#39;>** |  | defaults to undefined|
| **files** | **Array&lt;File&gt;** |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TemplateChatOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**201** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Not allowed to change the organization\&#39;s branding, or usage budget exceeded. |  -  |
|**409** | Company templates are not available to the organization. |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

