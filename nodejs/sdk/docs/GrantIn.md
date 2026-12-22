# GrantIn

A tier to give a user or group.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**subject_type** | **string** | One of user / agent / group. | [default to undefined]
**subject_id** | **string** |  | [default to undefined]
**role** | **string** | One of viewer / editor; a routine also takes approver. | [default to undefined]

## Example

```typescript
import { GrantIn } from '@neulandai/neuland-hub-sdk';

const instance: GrantIn = {
    subject_type,
    subject_id,
    role,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
