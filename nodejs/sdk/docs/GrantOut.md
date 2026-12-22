# GrantOut

A grant stored on an object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subject_type** | **string** | One of user / group / tenant. | [default to undefined]
**subject_id** | **string** |  | [default to undefined]
**object_type** | **string** |  | [default to undefined]
**object_id** | **string** |  | [default to undefined]
**role** | **string** |  | [default to undefined]

## Example

```typescript
import { GrantOut } from '@neulandai/neuland-hub-sdk';

const instance: GrantOut = {
    subject_type,
    subject_id,
    object_type,
    object_id,
    role,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
