# DocumentCopySkipped


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document_id** | **string** | Public id of the document left out. | [default to undefined]
**reason** | [**CopySkipReason**](CopySkipReason.md) | &#x60;not_found&#x60;: none the caller may open has this id. &#x60;not_ready&#x60;: still uploading or importing. &#x60;failed&#x60;: it could not be processed. &#x60;replaced&#x60;: a newer upload took its place. &#x60;file_missing&#x60;: its stored file is gone. &#x60;unsafe_path&#x60;: its name cannot be stored. &#x60;media_requires_chat&#x60;: only a chat takes this image or video. &#x60;unavailable&#x60;: its bytes cannot be copied on this tenant. | [default to undefined]

## Example

```typescript
import { DocumentCopySkipped } from '@neulandai/neuland-hub-sdk';

const instance: DocumentCopySkipped = {
    document_id,
    reason,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
