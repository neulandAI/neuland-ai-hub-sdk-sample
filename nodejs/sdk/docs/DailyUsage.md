# DailyUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date** | **string** | UTC day. | [default to undefined]
**total_tokens** | **number** | Tokens used on the day. | [default to undefined]
**cost** | **number** | Cost on the day. | [default to undefined]
**above_budget** | **boolean** | Whether the day used more than &#x60;high_usage_factor&#x60; × the daily token budget. Always false without a daily token budget. | [default to undefined]

## Example

```typescript
import { DailyUsage } from '@neulandai/neuland-hub-sdk';

const instance: DailyUsage = {
    date,
    total_tokens,
    cost,
    above_budget,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
