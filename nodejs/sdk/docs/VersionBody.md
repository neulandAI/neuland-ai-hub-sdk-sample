# VersionBody

`space_id` is the chat a playbook\'s new version comes from: the Routine keeps it as its source once nnext took the version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document** | **string** |  | [default to undefined]
**format** | **string** |  | [optional] [default to undefined]
**space_id** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { VersionBody } from '@neulandai/neuland-hub-sdk';

const instance: VersionBody = {
    document,
    format,
    space_id,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
