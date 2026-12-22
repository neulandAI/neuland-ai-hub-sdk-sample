# DailyUsageResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **string** |  | [default to undefined]
**days_in_month** | **number** |  | [default to undefined]
**daily_budget_cost** | **number** |  | [default to undefined]
**daily_budget_tokens** | **number** |  | [default to undefined]
**high_usage_factor** | **number** | Multiple of daily_budget_tokens above which a day is flagged. | [default to undefined]
**days** | [**Array&lt;DailyUsage&gt;**](DailyUsage.md) | Every day of the month in order, zero-filled where unused. | [default to undefined]

## Example

```typescript
import { DailyUsageResponse } from '@neulandai/neuland-hub-sdk';

const instance: DailyUsageResponse = {
    month,
    days_in_month,
    daily_budget_cost,
    daily_budget_tokens,
    high_usage_factor,
    days,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
