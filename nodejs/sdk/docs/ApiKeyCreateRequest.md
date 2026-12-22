# ApiKeyCreateRequest

Payload for creating an API key. All fields are optional.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** |  | [optional] [default to undefined]
**description** | **string** |  | [optional] [default to undefined]
**objects** | [**Array&lt;ApiKeyObject&gt;**](ApiKeyObject.md) |  | [optional] [default to undefined]

## Example

```typescript
import { ApiKeyCreateRequest } from '@neulandai/neuland-hub-sdk';

const instance: ApiKeyCreateRequest = {
    name,
    description,
    objects,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
