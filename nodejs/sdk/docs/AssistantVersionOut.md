# AssistantVersionOut

One snapshot of the assistant\'s configuration, as the version history lists it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **number** |  | [default to undefined]
**instructions** | **string** |  | [default to undefined]
**temperature** | **number** |  | [default to undefined]
**reasoning_effort** | **string** |  | [default to undefined]
**similarity_top_k** | **number** |  | [default to undefined]
**input_type** | **string** |  | [default to undefined]
**form_fields** | **Array&lt;any&gt;** |  | [default to undefined]
**restored_from_version** | **number** |  | [default to undefined]
**created_at** | **string** |  | [default to undefined]
**created_by_user_id** | **string** |  | [default to undefined]
**created_by_user_internal_id** | **number** |  | [default to undefined]
**llm_catalog** | [**VersionModelOut**](VersionModelOut.md) |  | [default to undefined]

## Example

```typescript
import { AssistantVersionOut } from '@neulandai/neuland-hub-sdk';

const instance: AssistantVersionOut = {
    version,
    instructions,
    temperature,
    reasoning_effort,
    similarity_top_k,
    input_type,
    form_fields,
    restored_from_version,
    created_at,
    created_by_user_id,
    created_by_user_internal_id,
    llm_catalog,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
