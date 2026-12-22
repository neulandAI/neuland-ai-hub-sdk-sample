# ChatGroupUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** | New name, up to 32 characters after trimming; may be empty. | [optional] [default to undefined]
**color** | [**ChatGroupColor**](ChatGroupColor.md) | New colour. | [optional] [default to undefined]

## Example

```typescript
import { ChatGroupUpdateIn } from '@neulandai/neuland-hub-sdk';

const instance: ChatGroupUpdateIn = {
    name,
    color,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
