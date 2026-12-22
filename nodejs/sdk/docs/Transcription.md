# Transcription

All URIs are relative to */api/hub*

|Method | HTTP request | Description|
|------------- | ------------- | -------------|
|[**transcriptionsCreateTranscription**](#transcriptionscreatetranscription) | **POST** /transcriptions/ | Transcribe an audio file|

# **transcriptionsCreateTranscription**
> TranscriptionOut transcriptionsCreateTranscription(requestParameters: TranscriptionTranscriptionsCreateTranscriptionRequest)

Transcribe an uploaded audio file and return the transcript synchronously.

### Example

```typescript
import {
    Transcription,
    Configuration
} from '@neulandai/neuland-hub-sdk';

const configuration = new Configuration();
const apiInstance = new Transcription(configuration);

let file: File; // (default to undefined)
let cookieName: string; // (optional) (default to undefined)
let language: string; // (optional) (default to undefined)
let diarize: boolean; //Label speakers in `segments`. Only the self-hosted Whisper service diarizes; other providers ignore it. (optional) (default to true)
let prompt: string; // (optional) (default to undefined)

const { status, data } = await apiInstance.transcriptionsCreateTranscription({
    file,
    cookieName,
    language,
    diarize,
    prompt
});
```

### Parameters

Pass these as properties of one request object (`TranscriptionTranscriptionsCreateTranscriptionRequest`).

|Name | Type | Description  | Notes|
|------------- | ------------- | ------------- | -------------|
| **file** | [**File**] |  | defaults to undefined|
| **cookieName** | [**string**] |  | (optional) defaults to undefined|
| **language** | [**string**] |  | (optional) defaults to undefined|
| **diarize** | [**boolean**] | Label speakers in &#x60;segments&#x60;. Only the self-hosted Whisper service diarizes; other providers ignore it. | (optional) defaults to true|
| **prompt** | [**string**] |  | (optional) defaults to undefined|


### Return type

**TranscriptionOut**

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
|**200** | Successful Response |  -  |
|**401** | Missing or invalid authentication. |  -  |
|**403** | Missing permission, or the tenant\&#39;s usage limit or plan is exhausted. |  -  |
|**413** | Audio file exceeds the 25 MB limit. |  -  |
|**415** | Unsupported audio content type. |  -  |
|**422** | The transcription provider refused the request, for example because it could not read the audio. |  -  |
|**502** | The transcription provider failed or returned an error. |  -  |
|**503** | Transcription is not configured or unavailable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

