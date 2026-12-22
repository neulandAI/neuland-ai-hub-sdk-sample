# ShareableTypeOut

One type the caller\'s tenant shares, and who may share it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object_type** | **string** |  | [default to undefined]
**roles** | **Array&lt;string&gt;** | The tiers a share may give. | [default to undefined]
**subject_kinds** | **Array&lt;string&gt;** |  | [default to undefined]
**sharer** | [**Tier**](Tier.md) |  | [default to undefined]
**permission** | **string** |  | [default to undefined]

## Example

```typescript
import { ShareableTypeOut } from '@neulandai/neuland-hub-sdk';

const instance: ShareableTypeOut = {
    object_type,
    roles,
    subject_kinds,
    sharer,
    permission,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
