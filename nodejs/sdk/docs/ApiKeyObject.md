# ApiKeyObject

One object a scoped key reaches, and how far.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **string** | Kind of object, as the sharing routes name it. | [default to undefined]
**id** | **string** | Public id of the object. | [default to undefined]
**role** | **string** | How far the key reaches it; never further than you do. | [default to undefined]

## Example

```typescript
import { ApiKeyObject } from '@neulandai/neuland-hub-sdk';

const instance: ApiKeyObject = {
    type,
    id,
    role,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
