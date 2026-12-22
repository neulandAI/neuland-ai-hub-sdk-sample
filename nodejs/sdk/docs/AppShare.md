# AppShare


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app** | **string** | HUB app the usage came from. api: calls made with your API keys. | [default to undefined]
**cost** | **number** |  | [default to undefined]
**total_tokens** | **number** |  | [default to undefined]
**share** | **number** | Percent of your cost (of tokens when the month cost nothing). | [default to undefined]

## Example

```typescript
import { AppShare } from '@neulandai/neuland-hub-sdk';

const instance: AppShare = {
    app,
    cost,
    total_tokens,
    share,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
