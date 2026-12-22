# AssistantDuplicateSkipped

What a duplicate left out: whatever the routes adding each would refuse.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tools** | **number** | Tools the tenant has not enabled or the caller may not use. | [default to undefined]
**libraries** | **number** | Knowledge bases the caller cannot open. | [default to undefined]
**tags** | **number** | Tags, when the caller may not tag assistants. | [default to undefined]
**files** | **number** | Files the caller may not copy, whose stored file is gone, or whose bytes cannot be copied on this tenant. | [default to undefined]
**model** | **boolean** | True when the caller may not use the original\&#39;s model: the copy runs on the tenant\&#39;s default. | [default to undefined]

## Example

```typescript
import { AssistantDuplicateSkipped } from '@neulandai/neuland-hub-sdk';

const instance: AssistantDuplicateSkipped = {
    tools,
    libraries,
    tags,
    files,
    model,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
