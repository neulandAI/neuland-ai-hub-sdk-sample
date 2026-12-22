# Artifacts

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**v1ArtifactAccess**](#v1artifactaccess) | **GET** /v1/artifacts/{artifact_id}/access | Who an artifact is shared with|
|[**v1ArtifactGranteeCandidates**](#v1artifactgranteecandidates) | **GET** /v1/artifacts/grantee-candidates | Who an artifact can be shared with: the tenant\&#39;s users, groups and the tenant|
|[**v1GrantArtifactAccess**](#v1grantartifactaccess) | **PUT** /v1/artifacts/{artifact_id}/access/{grantee_id} | Share an artifact with a user, a group or the whole tenant|
|[**v1ListArtifactVersions**](#v1listartifactversions) | **GET** /v1/artifacts/{artifact_id}/versions | Every publication of an artifact|
|[**v1ListArtifacts**](#v1listartifacts) | **GET** /v1/artifacts | Artifacts the caller can read; &#x60;space_id&#x60; narrows to one chat|
|[**v1ListMyArtifacts**](#v1listmyartifacts) | **GET** /v1/artifacts/mine | What the caller has published|
|[**v1ListSharedArtifacts**](#v1listsharedartifacts) | **GET** /v1/artifacts/shared | Artifacts somebody else shared with the caller|
|[**v1PreviewArtifact**](#v1previewartifact) | **GET** /v1/artifacts/{artifact_id}/{version_id}/preview | A published office file as the PDF its chat shows|
|[**v1PublishArtifact**](#v1publishartifact) | **POST** /v1/spaces/{space_id}/artifacts | Publish a workspace file into Hub storage|
|[**v1ReadArtifact**](#v1readartifact) | **GET** /v1/artifacts/{artifact_id}/{version_id}/content | A published version\&#39;s bytes|
|[**v1RenameArtifact**](#v1renameartifact) | **PATCH** /v1/artifacts/{artifact_id}/title | Name an artifact|
|[**v1RevokeArtifactAccess**](#v1revokeartifactaccess) | **DELETE** /v1/artifacts/{artifact_id}/access/{grantee_id} | Un-share an artifact from one grantee|
|[**v1RevokeArtifactLineage**](#v1revokeartifactlineage) | **DELETE** /v1/artifacts/{artifact_id} | Take an artifact down, every version of it|

# **v1ArtifactAccess**
> { [key: string]: any; } v1ArtifactAccess(requestParameters: ArtifactsV1ArtifactAccessRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ArtifactAccess({
    artifactId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ArtifactAccessRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **artifactId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1ArtifactGranteeCandidates**
> Array<GranteeCandidate> v1ArtifactGranteeCandidates(requestParameters: ArtifactsV1ArtifactGranteeCandidatesRequest = {})


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let q: string; // (optional) (default to '')
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ArtifactGranteeCandidates({
    q,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ArtifactGranteeCandidatesRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **q** | [**string**] |  | (optional) defaults to ''|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**Array<GranteeCandidate>**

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

# **v1GrantArtifactAccess**
> v1GrantArtifactAccess(requestParameters: ArtifactsV1GrantArtifactAccessRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration,
    GrantBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let granteeId: string; // (default to undefined)
let grantBody: GrantBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1GrantArtifactAccess({
    artifactId,
    granteeId,
    grantBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1GrantArtifactAccessRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **grantBody** | **GrantBody**|  | |
| **artifactId** | [**string**] |  | defaults to undefined|
| **granteeId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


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
|**204** | Successful Response |  -  |
|**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1ListArtifactVersions**
> { [key: string]: any; } v1ListArtifactVersions(requestParameters: ArtifactsV1ListArtifactVersionsRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListArtifactVersions({
    artifactId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ListArtifactVersionsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **artifactId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1ListArtifacts**
> { [key: string]: any; } v1ListArtifacts(requestParameters: ArtifactsV1ListArtifactsRequest = {})


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let spaceId: string; // (optional) (default to undefined)
let limit: number; // (optional) (default to 200)
let offset: number; // (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListArtifacts({
    spaceId,
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ListArtifactsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **spaceId** | [**string**] |  | (optional) defaults to undefined|
| **limit** | [**number**] |  | (optional) defaults to 200|
| **offset** | [**number**] |  | (optional) defaults to 0|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1ListMyArtifacts**
> { [key: string]: any; } v1ListMyArtifacts(requestParameters: ArtifactsV1ListMyArtifactsRequest = {})


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let limit: number; // (optional) (default to 100)
let offset: number; // (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListMyArtifacts({
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ListMyArtifactsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **limit** | [**number**] |  | (optional) defaults to 100|
| **offset** | [**number**] |  | (optional) defaults to 0|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1ListSharedArtifacts**
> { [key: string]: any; } v1ListSharedArtifacts(requestParameters: ArtifactsV1ListSharedArtifactsRequest = {})


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let limit: number; // (optional) (default to 100)
let offset: number; // (optional) (default to 0)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ListSharedArtifacts({
    limit,
    offset,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ListSharedArtifactsRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **limit** | [**number**] |  | (optional) defaults to 100|
| **offset** | [**number**] |  | (optional) defaults to 0|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1PreviewArtifact**
> any v1PreviewArtifact(requestParameters: ArtifactsV1PreviewArtifactRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let versionId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PreviewArtifact({
    artifactId,
    versionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1PreviewArtifactRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **artifactId** | [**string**] |  | defaults to undefined|
| **versionId** | [**string**] |  | defaults to undefined|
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

# **v1PublishArtifact**
> { [key: string]: any; } v1PublishArtifact(requestParameters: ArtifactsV1PublishArtifactRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration,
    PublishBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let spaceId: string; //`sp-` and 32 lowercase hex characters. A chat\'s space is `sp-` and the chat\'s public id without its dashes; the chat\'s public id itself (a UUID) is accepted in its place. (default to undefined)
let publishBody: PublishBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1PublishArtifact({
    spaceId,
    publishBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1PublishArtifactRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **publishBody** | **PublishBody**|  | |
| **spaceId** | [**string**] | &#x60;sp-&#x60; and 32 lowercase hex characters. A chat\&#39;s space is &#x60;sp-&#x60; and the chat\&#39;s public id without its dashes; the chat\&#39;s public id itself (a UUID) is accepted in its place. | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1ReadArtifact**
> any v1ReadArtifact(requestParameters: ArtifactsV1ReadArtifactRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let versionId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1ReadArtifact({
    artifactId,
    versionId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1ReadArtifactRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **artifactId** | [**string**] |  | defaults to undefined|
| **versionId** | [**string**] |  | defaults to undefined|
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

# **v1RenameArtifact**
> { [key: string]: any; } v1RenameArtifact(requestParameters: ArtifactsV1RenameArtifactRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration,
    RenameBody
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let renameBody: RenameBody; //
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RenameArtifact({
    artifactId,
    renameBody,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1RenameArtifactRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **renameBody** | **RenameBody**|  | |
| **artifactId** | [**string**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|


### Return type

**{ [key: string]: any; }**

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

# **v1RevokeArtifactAccess**
> v1RevokeArtifactAccess(requestParameters: ArtifactsV1RevokeArtifactAccessRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let granteeId: string; // (default to undefined)
let granteeType: 'user' | 'team' | 'organization'; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RevokeArtifactAccess({
    artifactId,
    granteeId,
    granteeType,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1RevokeArtifactAccessRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **artifactId** | [**string**] |  | defaults to undefined|
| **granteeId** | [**string**] |  | defaults to undefined|
| **granteeType** | [**&#39;user&#39; | &#39;team&#39; | &#39;organization&#39;**]**Array<&#39;user&#39; &#124; &#39;team&#39; &#124; &#39;organization&#39;>** |  | defaults to undefined|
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

# **v1RevokeArtifactLineage**
> v1RevokeArtifactLineage(requestParameters: ArtifactsV1RevokeArtifactLineageRequest)


### Example

```typescript
import {
    Artifacts,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Artifacts(configuration);

let artifactId: string; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.v1RevokeArtifactLineage({
    artifactId,
    cookieName
});
```

### Parameters

Pass these as properties of one request object (`ArtifactsV1RevokeArtifactLineageRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **artifactId** | [**string**] |  | defaults to undefined|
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

