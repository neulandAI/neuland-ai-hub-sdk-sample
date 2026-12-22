# AssistantDuplicateOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assistant** | [**Assistant**](Assistant.md) | The copy, private to the caller. | [default to undefined]
**files** | **number** | Files the copy takes. On a Spaces tenant their bytes are copied in the background: they show as uploading, then processing until ingested. | [default to undefined]
**skipped** | [**AssistantDuplicateSkipped**](AssistantDuplicateSkipped.md) |  | [default to undefined]

## Example

```typescript
import { AssistantDuplicateOut } from '@neulandai/neuland-hub-sdk';

const instance: AssistantDuplicateOut = {
    assistant,
    files,
    skipped,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
