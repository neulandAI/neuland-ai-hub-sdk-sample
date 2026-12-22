# UsageSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**month** | **string** | Reporting month (YYYY-MM). | [default to undefined]
**period_start** | **string** | Start of the month (UTC). | [default to undefined]
**period_end** | **string** | Start of the next month (UTC), when the budget resets. | [default to undefined]
**is_current_month** | **boolean** | Whether the month is still running. | [default to undefined]
**days_in_month** | **number** |  | [default to undefined]
**days_elapsed** | **number** |  | [default to undefined]
**cost** | **number** | Your cost in the month. | [default to undefined]
**budget** | **number** |  | [default to undefined]
**budget_source** | **string** |  | [default to undefined]
**plan_status** | [**PlanStatus**](PlanStatus.md) | Classification of the tenant\&#39;s active plan. | [default to undefined]
**remaining** | **number** |  | [default to undefined]
**percent_used** | **number** |  | [default to undefined]
**projected_month_end_cost** | **number** |  | [default to undefined]
**projected_over_budget** | **boolean** |  | [default to undefined]
**messages** | **number** | Chat messages you sent. | [default to undefined]
**total_tokens** | **number** | Tokens used in the month. | [default to undefined]
**busiest_day** | [**BusiestDay**](BusiestDay.md) |  | [default to undefined]

## Example

```typescript
import { UsageSummary } from '@neulandai/neuland-hub-sdk';

const instance: UsageSummary = {
    month,
    period_start,
    period_end,
    is_current_month,
    days_in_month,
    days_elapsed,
    cost,
    budget,
    budget_source,
    plan_status,
    remaining,
    percent_used,
    projected_month_end_cost,
    projected_over_budget,
    messages,
    total_tokens,
    busiest_day,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
